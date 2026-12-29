struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    TreeNode* invertTree(TreeNode* root) { // @5
        vector<TreeNode*> st; // @6
        if (root != nullptr) { // @7
            st.push_back(root); // @8
        }
        while (!st.empty()) { // @10
            TreeNode* p = st.back(); st.pop_back(); // @11
            TreeNode* tmp = p->left; // @12
            p->left = p->right; // @13
            p->right = tmp; // @14
            if (p->right != nullptr) { // @15
                st.push_back(p->right); // @16
            }
            if (p->left != nullptr) { // @18
                st.push_back(p->left); // @19
            }
        }
        return root; // @22
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // 该输入不符合紧凑层序约束
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // 先分配树根
        deque<TreeNode*> q; // 仅保存等待连接孩子的真实节点
        q.push_back(root); // 从根开始顺序建树
        size_t i = 1; // 从根之后的首个孩子开始
        while (i < a.size()) { // 每轮给一个父节点连接孩子
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // 该输入不符合紧凑层序约束
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // 连接左孩子并入队
            ++i; // 消费当前孩子位置
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // 连接右孩子并入队
            ++i; // 消费当前孩子位置
        }
        return root; // 返回组装好的根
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
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
return s.encode(s.invertTree(s.tree(a)));
