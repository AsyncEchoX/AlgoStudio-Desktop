struct TreeNode { // 每个节点保存值与两条孩子指针
    int val; // 节点的值
    TreeNode *left = nullptr, *right = nullptr; // 新节点的两侧均为空
    explicit TreeNode(int x) : val(x) {} // 初始化节点值
};

class Solution {
    deque<TreeNode> nodes; // 容器拥有各节点，尾部追加时已有节点地址保持有效
public:
    int sumNumbers(TreeNode* root) { // @5
        deque<TreeNode*> q; // @6
        deque<long long> prefix; // @7
        long long sum = 0; // @8
        if (root != nullptr) { // @9
            q.push_back(root); // @10
            prefix.push_back(0); // @11
        }
        while (!q.empty()) { // @13
            TreeNode* p = q.front(); q.pop_front(); // @14
            long long before = prefix.front(); prefix.pop_front(); // @15
            long long num = before * 10 + p->val; // @16
            if (p->left == nullptr && p->right == nullptr) { // @17
                sum += num; // @18
            }
            if (p->left != nullptr) { // @20
                q.push_back(p->left); // @21
                prefix.push_back(num); // @22
            }
            if (p->right != nullptr) { // @24
                q.push_back(p->right); // @25
                prefix.push_back(num); // @26
            }
        }
        if (sum > INT_MAX) throw invalid_argument("总和超过 32 位整数"); // @29
        return (int) sum; // @30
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
};
%%
auto a=in.words();
in.check(a.size()<=63,"最多 63 个位置");
vector<int> depth(2*a.size()+1);
depth[0]=1;
int end=1;
for (int i=0;i<int(a.size());++i) if(a[i]!="null"){
    in.check(a[i].size()==1 && a[i][0]>='0' && a[i][0]<='9' && depth[i]<=10,"节点须为一位数字且最多 10 层");
    depth[end++]=depth[i]+1;
    depth[end++]=depth[i]+1;
}
return s.sumNumbers(s.tree(a));
