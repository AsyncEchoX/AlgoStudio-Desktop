struct TreeNode { // @139 通过节点指针连接搜索树
    int val; // @140
    TreeNode *left = nullptr, *right = nullptr; // @141 新叶子的左右孩子均为空
    bool red = true; // @142
    explicit TreeNode(int key) : val(key) {} // @143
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
                root->red = false; // @12
            } else if (op[0] == 0) { // @13
                queries.push_back(searchBST(root, key) ? 1 : 0); // @14
            } else if (!searchBST(root, key)) { // @15
                continue; // @16
            } else { // @17
                if (!red(root->left) && !red(root->right)) { // @18
                    root->red = true; // @19
                }
                root = erase(root, key); // @21
                if (root) root->red = false; // @22
            }
        }
        vector<int> sorted; // @25
        inorder(root, sorted); // @26
        return {queries, sorted}; // @27 先列出查询结果，再列出剩余键
    }

    TreeNode* searchBST(TreeNode* root, int val) { // @30 沿搜索路径查找目标
        TreeNode* p = root; // @31
        while (p && p->val != val) { // @32
            p = val < p->val ? p->left : p->right; // @33
        }
        return p; // @35 找到时返回地址，否则返回空指针
    }

    TreeNode* insert(TreeNode* p, int key) { // @38 返回插入后的子树根
        if (!p) { // @39
            TreeNode* leaf = &nodes.emplace_back(key); // @40 在容器中为新叶子分配稳定地址
            return leaf; // @41
        }
        if (key < p->val) { // @43
            p->left = insert(p->left, key); // @44
        } else if (key > p->val) { // @45
            p->right = insert(p->right, key); // @46
        }
        p = balance(p); // @48 修复当前子树的颜色和形状，将 p 更新为新的子树根指针
        return p; // @49
    }

    bool red(TreeNode* p) { // @52 只把非空节点的红色父链接识别为红
        return p && p->red; // @53
    }

    TreeNode* left(TreeNode* p) { // @56 左旋并移交原根的颜色
        TreeNode* q = p->right; // @57
        p->right = q->left; // @58
        q->left = p; // @59
        q->red = p->red; // @60
        p->red = true; // @61
        return q; // @62
    }

    TreeNode* right(TreeNode* p) { // @65 右旋并移交原根的颜色
        TreeNode* q = p->left; // @66
        p->left = q->right; // @67
        q->right = p; // @68
        q->red = p->red; // @69
        p->red = true; // @70
        return q; // @71
    }

    void flip(TreeNode* p) { // @74 一起翻转父节点和两个孩子的链接颜色
        p->red = !p->red; // @75
        p->left->red = !p->left->red; // @76
        p->right->red = !p->right->red; // @77
    }

    TreeNode* balance(TreeNode* p) { // @80 从子树返回后恢复左倾约束
        if (red(p->right) && !red(p->left)) p = left(p); // @81
        if (red(p->left) && red(p->left->left)) p = right(p); // @82
        if (red(p->left) && red(p->right)) flip(p); // @83
        return p; // @84
    }

    TreeNode* moveLeft(TreeNode* p) { // @87 向左下降前为左侧移入红链接
        flip(p); // @88
        if (red(p->right->left)) { // @89
            p->right = right(p->right); // @90
            p = left(p); // @91
            flip(p); // @92
        }
        return p; // @94
    }

    TreeNode* moveRight(TreeNode* p) { // @97 向右下降前为右侧移入红链接
        flip(p); // @98
        if (red(p->left->left)) { // @99
            p = right(p); // @100
            flip(p); // @101
        }
        return p; // @103
    }

    TreeNode* eraseMin(TreeNode* p) { // @106 从非空子树中删除最小节点
        if (!p->left) { // @107
            return nullptr; // @108 移除最左端的节点
        }
        if (!red(p->left) && !red(p->left->left)) p = moveLeft(p); // @110
        p->left = eraseMin(p->left); // @111
        p = balance(p); // @112
        return p; // @113
    }

    TreeNode* erase(TreeNode* p, int key) { // @116 调用前已验证键在树内
        if (key < p->val) { // @117
            if (!red(p->left) && !red(p->left->left)) p = moveLeft(p); // @118
            p->left = erase(p->left, key); // @119
        } else { // @120
            if (red(p->left)) p = right(p); // @121
            if (key == p->val && !p->right) { // @122
                return nullptr; // @123 目标为可移除的叶子
            }
            if (!red(p->right) && !red(p->right->left)) p = moveRight(p); // @125
            if (key == p->val) { // @126
                TreeNode* next = p->right; // @127
                while (next->left) next = next->left; // @128
                p->val = next->val; // @129
                p->right = eraseMin(p->right); // @130
            } else { // @131
                p->right = erase(p->right, key); // @132
            }
        }
        p = balance(p); // @135
        return p; // @136
    }

    void inorder(TreeNode* p, vector<int>& out) { // @146 按中序收集所有剩余键
        if (!p) return; // @147
        inorder(p->left, out); // @148
        out.push_back(p->val); // @149
        inorder(p->right, out); // @150
    }
};
%%
auto ops = in.grid();
in.check(ops.size() <= 36, "最多 36 次操作");
for (const auto& op : ops)
    in.check(op.size() == 2 && op[0] >= -1 && op[0] <= 1, "每条操作为 1 键、0 键或 -1 键");
return s.process(ops);
