struct ListNode { // @21 节点地址用来区分重复值
    int val; // @22
    ListNode* next = nullptr; // @23 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @24 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* mergeTwoLists(ListNode* a, ListNode* b) { // @5 对两条升序链做原地归并
        ListNode dummy(0), *tail = &dummy; // @6 栈上哨兵只用于起步，返回时取其后继
        while (a && b) { // @7
            if (a->val <= b->val) { // @8
                tail->next = a; // @9
                a = a->next; // @10
            } else { // @11
                tail->next = b; // @12
                b = b->next; // @13
            }
            tail = tail->next; // @15
        }
        tail->next = a ? a : b; // @17
        return dummy.next; // @18
    }

    ListNode* list(const vector<int>& a) { // @27 从输入尾部向前构造链表
        ListNode* head = nullptr; // @28 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @29 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @30 在双端队列中直接构造并取得稳定地址
            p->next = head; // @31
            head = p; // @32 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @34
    }

    vector<int> values(ListNode* head) { // @37 只在无环结果上沿 next 读值
        vector<int> out; // @38
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @39
        return out; // @40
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
