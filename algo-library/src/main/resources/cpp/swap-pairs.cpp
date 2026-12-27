struct ListNode { // @19 节点地址用来区分重复值
    int val; // @20
    ListNode* next = nullptr; // @21 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @22 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* swapPairs(ListNode* head) { // @5 交换相邻的两个节点
        ListNode dummy(0); // @6 只在当前函数中使用栈上的哨兵
        dummy.next = head; // @7 dummy 是节点对象，用点号将原头指针保存到它的 next 成员
        ListNode* before = &dummy; // @8
        while (before->next && before->next->next) { // @9
            ListNode *a = before->next, *b = a->next; // @10
            a->next = b->next; // @11
            b->next = a; // @12
            before->next = b; // @13
            before = a; // @14
        }
        return dummy.next; // @16
    }

    ListNode* list(const vector<int>& a) { // @25 从输入尾部向前构造链表
        ListNode* head = nullptr; // @26 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @27 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @28 在双端队列中直接构造并取得稳定地址
            p->next = head; // @29
            head = p; // @30 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @32
    }

    vector<int> values(ListNode* head) { // @35 只在无环结果上沿 next 读值
        vector<int> out; // @36
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @37
        return out; // @38
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
return s.values(s.swapPairs(s.list(a)));
