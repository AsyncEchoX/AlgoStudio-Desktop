struct ListNode { // @29 节点地址用来区分重复值
    int val; // @30
    ListNode* next = nullptr; // @31 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @32 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* reverseKGroup(ListNode* head, int k) { // @5 每 k 项为一组原地反转
        ListNode dummy(0); // @6 只在当前函数中使用栈上的哨兵
        dummy.next = head; // @7
        ListNode* before = &dummy; // @8 前驱指向当前待反转组的前一个节点
        while (true) { // @9
            ListNode* end = before; // @10
            for (int i = 0; i < k && end; ++i) { // @11
                end = end->next; // @12
            }
            if (!end) break; // @14
            ListNode *first = before->next, *after = end->next; // @15
            ListNode *prev = after, *cur = first; // @16
            while (cur != after) { // @17
                ListNode* next = cur->next; // @18
                cur->next = prev; // @19
                prev = cur; // @20
                cur = next; // @21
            }
            before->next = prev; // @23
            before = first; // @24
        }
        return dummy.next; // @26
    }

    ListNode* list(const vector<int>& a) { // @35 从输入尾部向前构造链表
        ListNode* head = nullptr; // @36 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @37 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @38 在双端队列中直接构造并取得稳定地址
            p->next = head; // @39
            head = p; // @40 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @42
    }

    vector<int> values(ListNode* head) { // @45 只在无环结果上沿 next 读值
        vector<int> out; // @46
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @47
        return out; // @48
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
in.check(!a.empty(), "请至少输入一个节点");
int k = in.range(in.num(), 1, int(a.size()));
return s.values(s.reverseKGroup(s.list(a), k));
