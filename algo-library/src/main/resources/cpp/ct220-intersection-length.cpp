class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* getIntersectionNode(ListNode* a, ListNode* b) { // @5
        int diff = 0; // @6
        for (ListNode* p = a; p != nullptr; p = p->next) diff++; // @7
        for (ListNode* p = b; p != nullptr; p = p->next) diff--; // @8
        while (diff > 0) { // @9
            a = a->next; // @10
            diff--; // @11
        }
        while (diff < 0) { // @13
            b = b->next; // @14
            diff++; // @15
        }
        while (a != b) { // @17
            a = a->next; // @18
            b = b->next; // @19
        }
        return a; // @21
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

    ListNode* prefix(const vector<int>& a, ListNode* tail) { // 在共享后缀前面接入私有部分
        for (int i = int(a.size()) - 1; i >= 0; --i) { // 从后向前装配独有前缀
            ListNode* p = &nodes.emplace_back(a[i]); // 新前缀节点有独立地址
            p->next = tail; // 把当前尾节点的后继指针接到双方共享的首节点
            tail = p; // 新首节点
        }
        return tail; // 空前缀直接复用共用后缀
    }

    int position(ListNode* p, ListNode* target) { // 把相交节点转换为第一条链中的下标
        if (!target) return -1; // 无交点
        int i = 0; // 头的下标
        while (p != target) { p = p->next; ++i; } // 沿 A 数到交点
        return i; // 不是节点的值
    }
};
%%
auto a = in.ints();
auto b = in.ints();
auto c = in.ints();
in.check(a.size() + b.size() + c.size() <= 40, "三段合计最多 40 个节点");
auto tail = s.list(c);
auto ha = s.prefix(a, tail);
auto hb = s.prefix(b, tail);
return s.position(ha, s.getIntersectionNode(ha, hb));
