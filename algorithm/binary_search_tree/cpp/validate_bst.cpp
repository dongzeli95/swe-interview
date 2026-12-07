// https://leetcode.com/problems/validate-binary-search-tree/

// Given the root of a binary tree, determine if it is a valid binary search tree (BST).

// A valid BST is defined as follows:

// The left subtree
//  of a node contains only nodes with keys less than the node's key.
// The right subtree of a node contains only nodes with keys greater than the node's key.
// Both the left and right subtrees must also be binary search trees.

// Ex1:
// Input: root = [2,1,3]
// Output: true

// Ex2:
// Input: root = [5,1,4,null,null,3,6]
// Output: false
// Explanation: The root node's value is 5 but its right child's value is 4.


#include <iostream>
#include <cassert>

using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

// Time: O(n), Space: O(h)
bool isValid(TreeNode* root, const int* mn, const int* mx) {
    if (root == nullptr) {
        return true;
    }
    if (mn != nullptr && root->val <= *mn) {
        return false;
    }
    if (mx != nullptr && root->val >= *mx) {
        return false;
    }
    return isValid(root->left, mn, &root->val) && isValid(root->right, &root->val, mx);
}

bool isValidBST(TreeNode* root) {
    return isValid(root, nullptr, nullptr);
}

int main() {
    // Ex1: true
    TreeNode* root = new TreeNode(2);
    root->left = new TreeNode(1);
    root->right = new TreeNode(3);
    assert(isValidBST(root) == true);

    // Ex2: false
    TreeNode* root2 = new TreeNode(5);
    root2->left = new TreeNode(1);
    root2->right = new TreeNode(4);
    root2->right->left = new TreeNode(3);
    root2->right->right = new TreeNode(6);
    assert(isValidBST(root2) == false);

    cout << "All tests passed!" << endl;
    return 0;
}
