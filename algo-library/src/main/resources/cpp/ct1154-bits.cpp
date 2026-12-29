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
    vector<vector<int>> simulate(TreeNode* root,const vector<int>& more) { // @10
        CBTInserter app(root); // @11
        vector<int> parents; // @12
        for (int x:more) { // @13
            int value=app.insert(x); // @14
            parents.push_back(value); // @15
        }
        TreeNode* first=app.get_root(); // @17
        vector<int> level; // @18
        deque<TreeNode*> q; // @19
        q.push_back(first); // @20
        while (!q.empty()) { // @21
            TreeNode* node=q.front(); // @22
            q.pop_front(); // 删除已处理的容器位置。
            level.push_back(node->val); // @23
            if (node->left) { // @24
                q.push_back(node->left); // @25
            }
            if (node->right) { // @27
                q.push_back(node->right); // @28
            }
        }
        return {parents,level}; // @31
    }
    struct CBTInserter { // @33
        TreeNode* origin; // @34
        deque<TreeNode> added; // 插入器持有新增节点，尾部追加不会使原指针失效。
        int count=0; // @35
        CBTInserter(TreeNode* root) { // @36
            origin=root; // @37
            deque<TreeNode*> q; // @38
            q.push_back(root); // @39
            while (!q.empty()) { // @40
                TreeNode* node=q.front(); // @41
                q.pop_front(); // 删除已处理的容器位置。
                count++; // @42
                if (node->left) { // @43
                    q.push_back(node->left); // @44
                }
                if (node->right) { // @46
                    q.push_back(node->right); // @47
                }
            }
        }
        int insert(int x) { // @51
            TreeNode* child=&added.emplace_back(x); // @52
            count++; // @53
            int bit=bit_floor(unsigned(count))>>1; // @54
            TreeNode* parent=origin; // @55
            while (bit>1) { // @56
                parent=(count&bit)==0?parent->left:parent->right; // @57
                bit>>=1; // @58
            }
            if (count%2==0) { // @60
                parent->left=child; // @61
            } else { // @62
                parent->right=child; // @63
            }
            return parent->val; // @65
        }
        TreeNode* get_root() { // @67
            return origin; // @68
        }
    };
};
%%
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
for (const auto& token : rootTokens) if (token != "null") in.range(in.integer(token), 0, 5000);
in.check(root && rootTokens.size()<=31 && find(rootTokens.begin(),rootTokens.end(),"null")==rootTokens.end(),"初始层序必须非空、无缺位且至多 31 项。");
auto more=in.ints();
in.check(more.size()<=24,"至多插入 24 次。");
for(int x:more) in.range(x,0,5000);
return s.simulate(root,more);
