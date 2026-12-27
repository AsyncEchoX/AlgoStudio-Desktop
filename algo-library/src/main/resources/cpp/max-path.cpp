struct TreeNode { // @29 每个节点保存值与两条孩子指针
    int val; // @30
    TreeNode *left = nullptr, *right = nullptr; // @31 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @32 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    long long best = LLONG_MIN; // @5 使用 64 位记录整条路径和

    int maxPathSum(TreeNode* root) { // @7 题库中的 int 返回接口
        long long value = maximum(root); // 先取得完整的 64 位结果
        if (value < INT_MIN || value > INT_MAX) throw overflow_error("结果超出 int 范围"); // 显式检查窄化转换
        return int(value); // @8 确认不会截断后再返回
    }

    long long maximum(TreeNode* root) { // @11 桌面演示允许路径和大于 32 位
        best = LLONG_MIN; // @12 当所有值均为负数时也必须选中一个节点
        gain(root); // @13
        return best; // @14
    }

    long long gain(TreeNode* p) { // @17 计算可向父节点延伸的单侧贡献
        if (!p) { // @18
            return 0; // @19
        }
        long long left = max(0LL, gain(p->left)); // @21
        long long right = max(0LL, gain(p->right)); // @22
        long long through = p->val + left + right; // @23
        best = max(best, through); // @24
        long long up = p->val + max(left, right); // @25
        return up; // @26
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @35 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @36 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @37
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @38 先分配树根
        deque<TreeNode*> q; // @39 仅保存等待连接孩子的真实节点
        q.push_back(root); // @40
        size_t i = 1; // @41
        while (i < a.size()) { // @42
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @43
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @44 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @45 连接左孩子并入队
            ++i; // @46
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @47 连接右孩子并入队
            ++i; // @48
        }
        return root; // @50
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
auto root = s.tree(a);
in.check(root != nullptr, "最大路径和需要至少一个节点");
return s.maximum(root);
