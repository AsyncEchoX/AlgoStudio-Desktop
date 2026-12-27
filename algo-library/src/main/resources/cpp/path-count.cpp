struct TreeNode { // @26 每个节点保存值与两条孩子指针
    int val; // @27
    TreeNode *left = nullptr, *right = nullptr; // @28 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // @29 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    int pathSum(TreeNode* root, int targetSum) { // @5 统计从任意祖先向下的目标和路径
        unordered_map<long long,int> freq; // @6 前缀和用 64 位，频次只需整数
        freq[0LL] = 1; // @7
        int result = dfs(root, 0LL, targetSum, freq); // @8
        return result; // @9
    }

    int dfs(TreeNode* p, long long prefix, int target, unordered_map<long long,int>& freq) { // @12 递归共享同一张频率表，离开节点时恢复
        if (!p) { // @13
            return 0; // @14
        }
        long long sum = prefix + p->val; // @16
        int here = freq.contains(sum - target) ? freq.at(sum - target) : 0; // @17 只查询已有前缀，避免插入无效键
        ++freq[sum]; // @18
        int left = dfs(p->left, sum, target, freq); // @19
        int right = dfs(p->right, sum, target, freq); // @20
        if (--freq[sum] == 0) freq.erase(sum); // @21
        int total = here + left + right; // @22
        return total; // @23
    }

    int decode(const string& s) { // 要求完整的十进制整数，拒绝数字后的非法字符
        size_t used = 0; // 记录实际解析的字符数
        int value = stoi(s, &used); // 超出 int 范围会抛出异常
        if (used != s.size()) throw invalid_argument("节点必须是整数或 null"); // 不能只解析一部分
        return value; // 返回节点值
    }

    TreeNode* tree(const vector<string>& a) { // @32 从紧凑层序还原孩子关系
        if (a.empty() || (a.size() == 1 && a[0] == "null")) return nullptr; // @33 空树
        if (a[0] == "null") throw invalid_argument("空根不能再有孩子"); // @34
        TreeNode* root = &nodes.emplace_back(decode(a[0])); // @35 先分配树根
        deque<TreeNode*> q; // @36 仅保存等待连接孩子的真实节点
        q.push_back(root); // @37
        size_t i = 1; // @38
        while (i < a.size()) { // @39
            if (q.empty()) throw invalid_argument("输入中有找不到父节点的孩子"); // @40
            TreeNode* p = q.front(); // 取出第一个等待连接的父节点
            q.pop_front(); // @41 出队后在下一个父节点之前消费两个位置
            if (a[i] != "null") q.push_back(p->left = &nodes.emplace_back(decode(a[i]))); // @42 连接左孩子并入队
            ++i; // @43
            if (i < a.size() && a[i] != "null") q.push_back(p->right = &nodes.emplace_back(decode(a[i]))); // @44 连接右孩子并入队
            ++i; // @45
        }
        return root; // @47
    }
};
%%
auto a = in.words();
in.check(a.size() <= 63, "树的层序输入最多 63 个位置");
int target = in.num();
return s.pathSum(s.tree(a), target);
