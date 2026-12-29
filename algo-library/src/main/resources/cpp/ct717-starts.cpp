class Solution {
public:
    struct TreeNode { // @5
        int val; // @6
        TreeNode* left = nullptr, *right = nullptr; // @7
        explicit TreeNode(int val) : val(val) {} // @8
    };
    deque<TreeNode> pool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    TreeNode* makeTreeNode(int val) { // 在节点池中构造节点。
        pool.emplace_back(val); // 就地保存新节点。
        return &pool.back(); // 返回新节点的稳定地址。
    }
    struct ListNode { // @10
        int val; // @11
        ListNode* next = nullptr; // @12
        explicit ListNode(int val) : val(val) {} // @13
    };
    deque<ListNode> listPool; // 由解法对象管理节点的生命周期，向末尾添加不会使已有指针失效。
    ListNode* makeListNode(int val) { // 在节点池中构造节点。
        listPool.emplace_back(val); // 就地保存新节点。
        return &listPool.back(); // 返回新节点的稳定地址。
    }
    bool isSubPath(ListNode* head,TreeNode* root) { // @15
        vector<int> a; // @16
        while (head) { // @17
            a.push_back(head->val); // @18
            head = head->next; // @19
        }
        vector<TreeNode*> stack; // @21
        if (root) { // @22
            stack.push_back(root); // @23
        }
        while (!stack.empty()) { // @25
            auto node = stack.back(); // @26
            stack.pop_back(); // 移除栈顶。
            if (visit(node,a,0)) { // @27
                return true; // @28
            }
            if (node->right) { // @30
                stack.push_back(node->right); // @31
            }
            if (node->left) { // @33
                stack.push_back(node->left); // @34
            }
        }
        return false; // @37
    }
    bool visit(TreeNode* node,const vector<int>& a,int i) { // @39
        if (!node || node->val != a[i]) { // @40
            return false; // @41
        }
        if (i+1 == int(a.size())) { // @43
            return true; // @44
        }
        bool ok = visit(node->left,a,i+1) || visit(node->right,a,i+1); // @46
        return ok; // @47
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
in.check(!headValues.empty() && headValues.size()<=30,"链表长度为 1 至 30。");
for(int x:headValues) in.range(x,1,100);

auto rootTokens = in.words();
in.check(rootTokens.size() <= 63, "每棵树最多 63 个位置。");
Solution::TreeNode* root = rootTokens.empty() || rootTokens[0] == "null" ? nullptr : s.makeTreeNode(in.integer(rootTokens[0]));
queue<Solution::TreeNode*> rootQueue;
if (root) rootQueue.push(root);
int rootIndex = 1;
while (rootIndex < int(rootTokens.size()) && !rootQueue.empty()) {
    auto rootParent = rootQueue.front();
    rootQueue.pop();
    for (int rootSide = 0; rootSide < 2 && rootIndex < int(rootTokens.size()); ++rootSide) {
        string rootToken = rootTokens[rootIndex++];
        if (rootToken == "null") continue;
        auto rootChild = s.makeTreeNode(in.integer(rootToken));
        if (rootSide == 0) rootParent->left = rootChild;
        else rootParent->right = rootChild;
        rootQueue.push(rootChild);
    }
}
while (rootIndex < int(rootTokens.size())) in.check(rootTokens[rootIndex++] == "null", "树中有节点缺少父节点。");
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 1, 100);
return s.isSubPath(head,root);
