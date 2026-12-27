struct TreeNode { // @65 通过节点指针连接搜索树
    int val; // @66
    TreeNode *left = nullptr, *right = nullptr; // @67 新叶子的左右孩子均为空
    explicit TreeNode(int key) : val(key) {} // @68
};

class Solution {
    deque<TreeNode> nodes; // 每次构造都从尾部追加，删除时先解除链接，批次结束后统一释放
public:
    vector<vector<int>> process(const vector<vector<int>>& ops) { // @5 依次执行插入、查找和删除
        TreeNode* root = nullptr; // @6 初始树为空
        vector<int> queries; // @7
        for (const auto& op : ops) { // @8
            int key = op[1]; // @9
            if (op[0] == 1) { // @10
                root = insert(root, key); // @11
            } else if (op[0] == 0) { // @12
                queries.push_back(searchBST(root, key) ? 1 : 0); // @13
            } else { // @14
                root = erase(root, key); // @15
            }
        }
        vector<int> sorted; // @18
        inorder(root, sorted); // @19
        return {queries, sorted}; // @20 先列出查询结果，再列出剩余键
    }

    TreeNode* searchBST(TreeNode* root, int val) { // @23 沿搜索路径查找目标
        TreeNode* p = root; // @24
        while (p && p->val != val) { // @25
            p = val < p->val ? p->left : p->right; // @26
        }
        return p; // @28 找到时返回地址，否则返回空指针
    }

    TreeNode* insert(TreeNode* p, int key) { // @31 返回插入后的子树根
        if (!p) { // @32
            TreeNode* leaf = &nodes.emplace_back(key); // @33 在容器中为新叶子分配稳定地址
            return leaf; // @34
        }
        if (key < p->val) { // @36
            p->left = insert(p->left, key); // @37
        } else if (key > p->val) { // @38
            p->right = insert(p->right, key); // @39
        }
        return p; // @41
    }

    TreeNode* erase(TreeNode* p, int key) { // @44 返回删除后的子树根
        if (!p) { // @45
            return nullptr; // @46 已为空树，无需改动
        }
        if (key < p->val) { // @48
            p->left = erase(p->left, key); // @49
        } else if (key > p->val) { // @50
            p->right = erase(p->right, key); // @51
        } else { // @52
            if (!p->left || !p->right) { // @53
                TreeNode* child = p->left ? p->left : p->right; // @54
                return child; // @55
            }
            TreeNode* next = p->right; // @57
            while (next->left) next = next->left; // @58
            p->val = next->val; // @59
            p->right = erase(p->right, next->val); // @60
        }
        return p; // @62
    }

    void inorder(TreeNode* p, vector<int>& out) { // @71 按中序收集所有剩余键
        if (!p) return; // @72
        inorder(p->left, out); // @73
        out.push_back(p->val); // @74
        inorder(p->right, out); // @75
    }
};
%%
auto ops = in.grid();
in.check(ops.size() <= 36, "最多 36 次操作");
for (const auto& op : ops)
    in.check(op.size() == 2 && op[0] >= -1 && op[0] <= 1, "每条操作为 1 键、0 键或 -1 键");
return s.process(ops);
