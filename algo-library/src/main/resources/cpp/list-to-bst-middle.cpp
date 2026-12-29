class Solution {
public:
    struct ListNode { // @5
        int val; // @6
        ListNode* next = nullptr; // @7
        explicit ListNode(int val) : val(val) {} // @8
    };
    deque<ListNode> poolListNode; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        poolListNode.emplace_back(val); // 就地保存新节点。
        return &poolListNode.back(); // 返回新节点的稳定地址。
    }
    struct TreeNode { // @10
        int val; // @11
        TreeNode* left = nullptr, *right = nullptr; // @12
        explicit TreeNode(int val) : val(val) {} // @13
    };
    deque<TreeNode> poolTreeNode; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    TreeNode* makeTreeNode(int val) { // 在节点池中构造节点。
        poolTreeNode.emplace_back(val); // 就地保存新节点。
        return &poolTreeNode.back(); // 返回新节点的稳定地址。
    }
    TreeNode* sortedListToBST(ListNode* head) { // @15
        TreeNode* root = fromRange(head, nullptr); // @16
        return root; // @17
    }

    TreeNode* fromRange(ListNode* first, ListNode* end) { // @20
        if (first == end) { // @21
            return nullptr; // @22
        }
        ListNode* slow = first; // @24
        ListNode* fast = first; // @25
        while (fast != end && fast->next != end) { // @26
            slow = slow->next; // @27
            fast = fast->next->next; // @28
        }
        TreeNode* root = makeTreeNode(slow->val); // @30
        root->left = fromRange(first, slow); // @31
        root->right = fromRange(slow->next, end); // @32
        return root; // @33
    }
};
%%
auto headValues = in.ints();
in.check(headValues.size() <= 100, "链表最多 100 项。");
Solution::ListNode* head = nullptr;
for (int headIndex = int(headValues.size()) - 1; headIndex >= 0; --headIndex) {
    auto headChild = s.makeListNode(headValues[headIndex]);
    headChild->next = head;
    head = headChild;
}
Solution::ListNode* curIn = head;
while (curIn != nullptr && curIn->next != nullptr) {
    in.check(curIn->val < curIn->next->val, "链表值必须严格递增。"s);
    curIn = curIn->next;
}
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.sortedListToBST(head));
while (!level.empty()) {
    auto node = level.front();
    level.pop();
    if (!node) result.push_back("null");
    else {
        in.check(result.size() <= 512, "返回的结构不是树。");
        result.push_back(to_string(node->val));
        level.push(node->left);
        level.push(node->right);
    }
}
while (!result.empty() && result.back() == "null") result.pop_back();
return result;
