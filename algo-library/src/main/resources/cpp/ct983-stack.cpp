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
    TreeNode* str2tree(const string& s) { // @10
        int n = s.size(); // @11
        if (n==0) { // @12
            return nullptr; // @13
        }
        vector<TreeNode*> stack; // @15
        vector<int> sides; // @16
        int i = 0; // @17
        while (i<n) { // @18
            char ch = s[i]; // @19
            if (ch=='(') { // @20
                sides.back()++; // @21
                i++; // @22
                if (s[i]==')') { // @23
                    i++; // @24
                }
            } else if (ch==')') { // @26
                stack.pop_back(); // @27
                sides.pop_back(); // @28
                i++; // @29
            } else { // @30
                int start = i; // @31
                i++; // @32
                while (i<n && isdigit(s[i])) { // @33
                    i++; // @34
                }
                int value = stoi(s.substr(start,i-start)); // @36
                auto node = makeTreeNode(value); // @37
                if (!stack.empty()) { // @38
                    auto parent = stack.back(); // @39
                    if (sides.back()==1) { // @40
                        parent->left = node; // @41
                    } else { // @42
                        parent->right = node; // @43
                    }
                }
                stack.push_back(node); // @46
                sides.push_back(0); // @47
            }
        }
        return stack.back(); // @50
    }
};
%%
string text=in.line();
int n=text.length();
in.check(n<=80,"输入至多 80 个字符。");
vector<int> depthCount(81);
int depth=0;
for(int i=0;i<n;){ char ch=text[i];
if(i==0 || text[i-1]==40 && ch!=41){ if(ch==45)i++;
int start=i;
while(i<n && text[i]>=48 && text[i]<=57)i++;
in.check(i>start && i-start<=4,"节点需有一至四位数字。");
} else if(ch==40){ in.check(++depthCount[depth]<=2,"每个节点至多两个孩子。");
depth++;
depthCount[depth]=0;
i++;
} else { in.check(ch==41 && depth>0,"括号或数字位置不正确。");
depth--;
i++;
} } in.check(depth==0,"括号未闭合。");
vector<string> result;
queue<Solution::TreeNode*> level;
level.push(s.str2tree(text));
while (!level.empty()) {
    auto node = level.front();
    level.pop();
    if (!node) result.push_back("null");
    else {
        in.check(result.size() <= 512, "返回的结构不是树。");
        result.push_back(to_string(node->val));
        level.push(node->left);
        level.push(node->right);
    }
}
while (!result.empty() && result.back() == "null") result.pop_back();
return result;
