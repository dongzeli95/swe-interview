"""
Rabbit: Delayed Job Scheduler with Bounded Concurrency

Implement a Scheduler(size, error) where
  - schedule(f, n) runs job f after a delay of n milliseconds, but at most
    `size` jobs may be pending/running at once; schedule() blocks the caller
    while the limit is reached;
  - if a job raises, the exception is passed to the `error` callback (anything
    that is not an Exception is reported as "Unknown error");
  - wait() blocks until every scheduled job has finished;
  - the error callback must not be None.

    Scheduler(2, error); schedule jobs (1, 1000ms), (2, 150ms, throws),
    (2, 1500ms, throws), (3, 100ms), (4, 3000ms)
    -> prints 2, Error: Unknown error, 1, 3, 2, Error: err, 4, then Waited ~4100ms

Approaches:
1. A condition variable guarding a counter of in-flight jobs. schedule() waits
   until count < size, increments it and starts a worker thread that sleeps,
   runs the job, reports errors, then decrements the counter and notifies.
   wait() waits until the counter reaches zero.
   Time: O(1) per call (plus the delays), Space: O(size) threads.
"""
import threading
import time


class Scheduler:
    def __init__(self, size, error):
        if error is None:
            raise RuntimeError("non null error callback required")
        self._size = size
        self._error = error
        self._count = 0
        self._cond = threading.Condition()

    def schedule(self, f, n):
        """Run f after n milliseconds; block while `size` jobs are in flight."""
        with self._cond:
            self._cond.wait_for(lambda: self._count < self._size)
            self._count += 1

        def worker():
            time.sleep(n / 1000.0)
            try:
                f()
            except Exception as e:
                self._error(e)
            except BaseException:
                self._error(RuntimeError("Unknown error"))
            finally:
                with self._cond:
                    self._count -= 1
                    self._cond.notify_all()

        threading.Thread(target=worker, daemon=True).start()

    def wait(self):
        with self._cond:
            self._cond.wait_for(lambda: self._count == 0)


class _Opaque(BaseException):
    """Stands in for the C++ `throw "err"` of a non-std::exception type."""


if __name__ == "__main__":
    log = []
    log_lock = threading.Lock()

    def emit(msg):
        with log_lock:
            log.append(msg)

    def on_error(e):
        emit("Error: %s" % e)

    def job_that_throws_opaque():
        emit("2")
        raise _Opaque("err")

    def job_that_throws_out_of_range():
        emit("2")
        raise IndexError("err")

    try:
        Scheduler(2, None)
        assert False
    except RuntimeError:
        pass

    start = time.monotonic()
    scheduler = Scheduler(2, on_error)
    scheduler.schedule(lambda: emit("1"), 1000)
    scheduler.schedule(job_that_throws_opaque, 150)
    scheduler.schedule(job_that_throws_out_of_range, 1500)
    scheduler.schedule(lambda: emit("3"), 100)
    scheduler.schedule(lambda: emit("4"), 3000)
    scheduler.wait()
    waited_ms = int((time.monotonic() - start) * 1000)

    assert log == ["2", "Error: Unknown error", "1", "3", "2", "Error: err", "4"], log
    assert 4000 <= waited_ms < 8000, waited_ms

    print("All tests passed.")
