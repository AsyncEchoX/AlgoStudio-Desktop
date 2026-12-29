struct ListNode { // @14 节点地址用来区分重复值
    int val; // @15
    ListNode* next = nullptr; // @16 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @17 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) { // @5 查找第一处共享节点
        ListNode *p = headA, *q = headB; // @6
        while (p != q) { // @7 比较地址，两个空指针也表示遍历结束
            p = p ? p->next : headB; // @8 第一个指针走完 A 后改走 B
            q = q ? q->next : headA; // @9 另一个指针走完 B 后改走 A
        }
        return p; // @11 共享节点地址或空指针
    }

    ListNode* list(const vector<int>& a) { // @20 从输入尾部向前构造链表
        ListNode* head = nullptr; // @21 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @22 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @23 在双端队列中直接构造并取得稳定地址
            p->next = head; // @24
            head = p; // @25 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @27
    }

    ListNode* prefix(const vector<int>& a, ListNode* tail) { // @30 在共享后缀前面接入私有部分
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @31
            ListNode* p = &nodes.emplace_back(a[i]); // @32 新前缀节点有独立地址
            p->next = tail; // @33 把当前尾节点的后继指针接到双方共享的首节点
            tail = p; // @34
        }
        return tail; // @36
    }

    int position(ListNode* p, ListNode* target) { // @39 把相交节点转换为第一条链中的下标
        if (!target) return -1; // @40
        int i = 0; // @41
        while (p != target) { p = p->next; ++i; } // @42
        return i; // @43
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
