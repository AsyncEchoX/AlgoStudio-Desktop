class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* mergeTwoLists(ListNode* a, ListNode* b) { // @5
        if (a == nullptr || b == nullptr) { // @6
            return a == nullptr ? b : a; // @7
        }
        ListNode* first; // @9
        if (a->val <= b->val) { // @10
            first = a; // @11
            a = a->next; // @12
        } else { // @13
            first = b; // @14
            b = b->next; // @15
        }
        ListNode* rest = mergeTwoLists(a, b); // @17
        first->next = rest; // @18
        return first; // @19
    }

    deque<ListNode> nodes; // 节点由双端队列拥有，尾部追加不会使已有节点的地址失效
    ListNode* list(const vector<int>& values) { // 将一行输入连成单链表
        ListNode* head = nullptr; // 初始链表为空
        for (int i = int(values.size()) - 1; i >= 0; --i) { // 倒序头插保持原序
            ListNode* node = &nodes.emplace_back(values[i]); // 在稳定的存储位置创建节点
            node->next = head; // 让新节点接住已有的链
            head = node; // 令 head 指向新建节点，下一次在它前面插入
        }
        return head; // 返回新链的首节点指针，输入为空时返回 nullptr
    }
    vector<int> values(ListNode* head) { // 沿当前链依次读取节点
        vector<int> ans; // 顺序收集节点值
        for (; head; head = head->next) ans.push_back(head->val); // head 非空时收集节点值并前进，遇到 nullptr 即停止
        return ans; // 按链表顺序输出
    }
};
%%
auto a = in.ints();
auto b = in.ints();
in.check(a.size() + b.size() <= 40, "两条链合计最多 40 个节点");
in.check(is_sorted(a.begin(),a.end()) && is_sorted(b.begin(),b.end()), "每条输入链都需升序");
auto left = s.list(a);
auto right = s.list(b);
return s.values(s.mergeTwoLists(left, right));
