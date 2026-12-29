struct Node { // @57 缓存节点存放键、值和双向链接
    int key, value; // @58
    Node *prev = nullptr, *next = nullptr; // @59 这两条指针只描述顺序，不承担所有权
    Node(int k, int v) : key(k), value(v) {} // @60 用初始化列表写入键和值，prev 和 next 沿用成员初值 nullptr
};

class Solution {
    class LRUCache { // @5 哈希表持有节点，双向链表保存最近访问顺序
        int capacity; // @6
        unordered_map<int, unique_ptr<Node>> index; // @7 每个键独占一个节点，从表中删除时自动释放
        Node head{0,0}, tail{0,0}; // @8 两个哨兵和缓存对象的生命周期相同
    public:
        explicit LRUCache(int limit) { // @10 新缓存中没有有效数据
            capacity = limit; // @11
            head.next = &tail; // @12
            tail.prev = &head; // @13
        }

        void unlink(Node* p) { // @16 只从使用顺序中摘下 p
            p->prev->next = p->next; // @17
            p->next->prev = p->prev; // @18
        }

        void prepend(Node* p) { // @21 将节点放到最近使用的位置
            p->prev = &head; // @22
            p->next = head.next; // @23
            p->next->prev = p; // @24
            head.next = p; // @25
        }

        int get(int key) { // @28 读取键并刷新使用顺序
            auto it = index.find(key); // 查找不会向表中插入空值
            Node* p = it == index.end() ? nullptr : it->second.get(); // @29 取得表内节点的非拥有指针
            if (!p) { // @30
                return -1; // @31
            }
            unlink(p); // @33
            prepend(p); // @34
            return p->value; // @35
        }

        void put(int key, int value) { // @38 插入新键或更新已有值
            auto it = index.find(key); // 一次查找判断是否命中
            Node* p = it == index.end() ? nullptr : it->second.get(); // @39
            if (p) { // @40
                unlink(p); // @41
                p->value = value; // @42
            } else { // @43
                auto fresh = make_unique<Node>(key, value); // @44 新建有明确所有者的节点
                p = fresh.get(); // 暂存节点地址用于连接双向链表
                index.emplace(key, move(fresh)); // @45 将所有权转交给哈希表
            }
            prepend(p); // @47
            if (int(index.size()) > capacity) { // @48
                Node* oldest = tail.prev; // @49
                unlink(oldest); // @50
                int evicted = oldest->key; // 在销毁节点之前取出键
                index.erase(evicted); // @51 删除索引并释放节点
            }
        }
    };

public:
    vector<int> apply(int capacity, const vector<vector<int>>& ops) { // @63 顺序执行缓存命令
        LRUCache cache(capacity); // @64
        vector<int> out; // @65
        for (const auto& op : ops) { // @66
            if (op[0] == 1) cache.put(op[1], op[2]); // @67
            else out.push_back(cache.get(op[1])); // @68
        }
        return out; // @70
    }
};
%%
int capacity = in.range(in.num(), 1, 12);
auto ops = in.grid();
in.check(ops.size() <= 40, "最多 40 条缓存操作");
for (const auto& row : ops)
    in.check(row.size() == 3 && (row[0] == 1 || (row[0] == 0 && row[2] == 0)), "写入用 1 k v，读取用 0 k 0");
return s.apply(capacity, ops);
