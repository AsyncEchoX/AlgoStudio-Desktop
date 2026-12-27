struct TreeNode { // @115 通过节点指针连接搜索树
    int val; // @116
    TreeNode *left = nullptr, *right = nullptr; // @117 新叶子的左右孩子均为空
    int height = 1; // @118
    explicit TreeNode(int key) : val(key) {} // @119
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
        p = balance(p); // @41 平衡子树后将 p 更新为新的子树根指针
        return p; // @42
    }

    TreeNode* erase(TreeNode* p, int key) { // @45 返回删除后的子树根
        if (!p) { // @46
            return nullptr; // @47 已为空树，无需改动
        }
        if (key < p->val) { // @49
            p->left = erase(p->left, key); // @50
        } else if (key > p->val) { // @51
            p->right = erase(p->right, key); // @52
        } else { // @53
            if (!p->left || !p->right) { // @54
                TreeNode* child = p->left ? p->left : p->right; // @55
                return child; // @56
            }
            TreeNode* next = p->right; // @58
            while (next->left) next = next->left; // @59
            p->val = next->val; // @60
            p->right = erase(p->right, next->val); // @61
        }
        p = balance(p); // @63
        return p; // @64
    }

    int height(TreeNode* p) { // @67 空树高度为 0
        return p ? p->height : 0; // @68
    }

    void pull(TreeNode* p) { // @71 用最新的孩子高度更新当前节点
        p->height = 1 + max(height(p->left), height(p->right)); // @72
    }

    int diff(TreeNode* p) { // @75 计算平衡因子
        return height(p->left) - height(p->right); // @76
    }

    TreeNode* balance(TreeNode* p) { // @79 先更新高度，再按失衡方向选择旋转
        pull(p); // @80
        int d = diff(p); // @81
        if (d > 1) { // @82
            if (diff(p->left) < 0) { // @83
                p->left = left(p->left); // @84
            }
            return right(p); // @86
        }
        if (d < -1) { // @88
            if (diff(p->right) > 0) { // @89
                p->right = right(p->right); // @90
            }
            return left(p); // @92
        }
        return p; // @94
    }

    TreeNode* right(TreeNode* p) { // @97 右旋令左孩子上移
        TreeNode* q = p->left; // @98
        p->left = q->right; // @99
        q->right = p; // @100
        pull(p); // @101
        pull(q); // @102
        return q; // @103
    }

    TreeNode* left(TreeNode* p) { // @106 左旋令右孩子上移
        TreeNode* q = p->right; // @107
        p->right = q->left; // @108
        q->left = p; // @109
        pull(p); // @110
        pull(q); // @111
        return q; // @112
    }

    void inorder(TreeNode* p, vector<int>& out) { // @122 按中序收集所有剩余键
        if (!p) return; // @123
        inorder(p->left, out); // @124
        out.push_back(p->val); // @125
        inorder(p->right, out); // @126
    }
};
%%
auto ops = in.grid();
in.check(ops.size() <= 36, "最多 36 次操作");
for (const auto& op : ops)
    in.check(op.size() == 2 && op[0] >= -1 && op[0] <= 1, "每条操作为 1 键、0 键或 -1 键");
return s.process(ops);
