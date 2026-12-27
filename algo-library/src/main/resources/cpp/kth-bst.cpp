struct TreeNode { // @23 每个节点保存值与两条孩子指针
    int val; // @24
    TreeNode *left = nullptr, *right = nullptr; // @25 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @26 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    int kthSmallest(TreeNode* root, int k) { // @5 用显式栈按中序访问节点
        vector<TreeNode*> stack; // @6 把 vector 尾部当作栈顶
        TreeNode* p = root; // @7
        while (p || !stack.empty()) { // @8
            while (p) { // @9
                stack.push_back(p); // @10
                p = p->left; // @11
            }
            p = stack.back(); // 读取当前最小的未访问节点地址
            stack.pop_back(); // @13 弹出栈顶，正式访问该节点
            --k; // @14
            if (k == 0) { // @15
                return p->val; // @16
            }
            p = p->right; // @18
        }
        throw invalid_argument("名次超过节点数量"); // @20
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @29 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @30 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @31
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @32 先分配树根
        deque<TreeNode*> q; // @33 仅保存等待连接孩子的真实节点
        q.push_back(root); // @34
        size_t i = 1; // @35
        while (i < a.size()) { // @36
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @37
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @38 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @39 连接左孩子并入队
            ++i; // @40
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @41 连接右孩子并入队
            ++i; // @42
        }
        return root; // @44
    }

    int sizeOfBST(TreeNode* p, long long low, long long high) { // @47 检查严格有序性并统计节点数
        if (!p) return 0; // @48
        if (p->val <= low || p->val >= high) throw invalid_argument("请给出无重复键的二叉搜索树"); // @49
        return 1 + sizeOfBST(p->left, low, p->val) + sizeOfBST(p->right, p->val, high); // @50
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
auto root = s.tree(a);
int n = s.sizeOfBST(root, LLONG_MIN, LLONG_MAX);
in.check(n > 0, "搜索树不能为空");
int k = in.range(in.num(), 1, n);
return s.kthSmallest(root, k);
