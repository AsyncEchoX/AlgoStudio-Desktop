struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* buildTree(vector<int>& pre, vector<int>& order) { // @5
        int n = int(pre.size()); // @6
        if (n == 0) { // @7
            return nullptr; // @8
        }
        TreeNode* root = &nodes.emplace_back(pre[0]); // @10
        vector<TreeNode*> st; // @11
        st.push_back(root); // @12
        int j = 0; // @13
        for (int i = 1; i < n; i++) { // @14
            TreeNode* parent = nullptr; // @15
            while (!st.empty() && st.back()->val == order[j]) { // @16
                parent = st.back(); st.pop_back(); // @17
                j++; // @18
            }
            TreeNode* p = &nodes.emplace_back(pre[i]); // @20
            if (parent == nullptr) { // @21
                st.back()->left = p; // @22
            } else { // @23
                parent->right = p; // @24
            }
            st.push_back(p); // @26
        }
        while (!st.empty()) { // @28
            TreeNode* top = st.back(); st.pop_back(); // @29
            if (top->val != order[j++]) { // @30
                throw invalid_argument("两行遍历不一致"); // @31
            }
        }
        return root; // @34
    }

    vector<string> encode(TreeNode* root) { // 按层保存数值和中间缺失的孩子
        vector<string> values; // 使用字符串同时表示节点值和 null 标记
        vector<TreeNode*> q; // 输出时允许空指针占位
        q.push_back(root); // 从树根开始
        for (size_t i = 0; i < q.size(); ++i) { // 模拟队列的读取位置
            TreeNode* p = q[i]; // 取得当前层序项
            values.push_back(p ? to_string(p->val) : "null"); // 缺失的孩子写作 null
            if (p) { q.push_back(p->left); q.push_back(p->right); } // 空位置不再展开
        }
        while (!values.empty() && values.back() == "null") values.pop_back(); // 去掉尾部空位
        return values; // 空树输出 []
    }
};
%%
auto pre = in.ints();
auto order = in.ints();
in.check(pre.size()<=31 && pre.size()==order.size() && set<int>(order.begin(),order.end()).size()==order.size(), "遍历必须等长、节点互异且不超过 31 个");
return s.encode(s.buildTree(pre, order));
