class Solution {
    struct Node { // @47 一个节点表示一个已经到达的前缀
        array<unique_ptr<Node>,26> child{}; // @48 每个孩子只有一个父节点，缺失时保持空指针
        bool end = false; // @49 新前缀尚未被登记为完整单词
    };

public:
    class Trie { // @5 前缀树保存所有共用前缀
        Node root; // @6 根节点表示空前缀
    public:
        Trie() = default; // 让编译器生成默认构造函数，根节点随对象初始化

        void insert(const string& word) { // @11 将小写字母依次加入前缀树
            Node* p = &root; // @12 从根的地址开始
            for (size_t i = 0; i < word.size(); ++i) { // @13
                int k = word[i] - 'a'; // @14
                if (!p->child[k]) { // @15
                    p->child[k] = make_unique<Node>(); // @16 新节点由当前父节点拥有
                }
                p = p->child[k].get(); // @18 沿孩子指针下降，保留原有所有权
            }
            p->end = true; // @20
        }

        bool search(const string& word) { // @23 匹配完整单词
            Node* p = walk(word); // @24
            bool ok = p && p->end; // @25
            return ok; // @26
        }

        bool startsWith(const string& prefix) { // @29 只检查路径
            Node* p = walk(prefix); // @30
            return p != nullptr; // @31
        }

    private:
        Node* walk(const string& word) { // @34 沿给定字母路径查找末端节点
            Node* p = &root; // @35
            for (size_t i = 0; i < word.size(); ++i) { // @36
                p = p->child[word[i] - 'a'].get(); // @37 取出下一个节点的地址
                if (!p) { // @38
                    return nullptr; // @39 路径缺失，立即停止
                }
            }
            return p; // @42
        }
    };

    vector<bool> apply(const vector<string>& commands) { // @52 顺序处理插入和查询
        Trie tree; // @8,53 创建空字典，根节点只表示空前缀，所有孩子指针均为空
        vector<bool> out; // @54
        for (const string& cmd : commands) { // @55
            string word = cmd.substr(1); // @56
            switch (cmd[0]) { // @57
                case '+': tree.insert(word); break; // @58
                case '?': out.push_back(tree.search(word)); break; // @59
                case '^': out.push_back(tree.startsWith(word)); break; // @60
                default: throw invalid_argument("未知指令"); // @61
            }
        }
        return out; // @64
    }
};
%%
auto commands = in.words();
int total = 0;
for (const string& cmd : commands) {
    in.check(cmd.size() >= 2 && cmd.size() <= 13 && string("+?^").find(cmd[0]) != string::npos &&
            all_of(cmd.begin() + 1, cmd.end(), [](char c) { return c >= 'a' && c <= 'z'; }),
            "操作为 +词、?词 或 ^前缀，使用 1 至 12 个小写字母");
    total += int(cmd.size()) - 1;
}
in.check(total <= 60, "全部操作最多演示 60 个字母");
return s.apply(commands);
