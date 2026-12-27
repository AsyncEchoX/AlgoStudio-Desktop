struct TreeNode { // @27 每个节点保存值与两条孩子指针
    int val; // @28
    TreeNode *left = nullptr, *right = nullptr; // @29 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @30 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    vector<int> rightSideView(TreeNode* root) { // @5 每层最后访问的节点构成右视图
        vector<int> ans; // @6
        deque<TreeNode*> q; // @7 队列保存还未处理的节点地址
        if (root) q.push_back(root); // @8
        while (!q.empty()) { // @9
            int size = int(q.size()); // @10
            for (int i = 0; i < size; ++i) { // @11
                TreeNode* p = q.front(); // 读取队首节点
                q.pop_front(); // @12 将已读取的节点移出队列
                if (i == size - 1) { // @13
                    ans.push_back(p->val); // @14
                }
                if (p->left) { // @16
                    q.push_back(p->left); // @17
                }
                if (p->right) { // @19
                    q.push_back(p->right); // @20
                }
            }
        }
        return ans; // @24
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @33 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @34 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @35
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @36 先分配树根
        deque<TreeNode*> q; // @37 仅保存等待连接孩子的真实节点
        q.push_back(root); // @38
        size_t i = 1; // @39
        while (i < a.size()) { // @40
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @41
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @42 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @43 连接左孩子并入队
            ++i; // @44
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @45 连接右孩子并入队
            ++i; // @46
        }
        return root; // @48
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
return s.rightSideView(s.tree(a));
