struct ListNode { // @38 节点地址用来区分重复值
    int val; // @39
    ListNode* next = nullptr; // @40 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @41 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    bool isPalindrome(ListNode* head) { // @5 判断回文并恢复原有结构
        if (!head || !head->next) { // @6
            return true; // @7
        }
        ListNode *slow = head, *fast = head; // @9
        while (fast->next && fast->next->next) { // @10
            slow = slow->next; // @11
            fast = fast->next->next; // @12
        }
        ListNode* second = reverse(slow->next); // @14
        slow->next = second; // @15
        bool ok = true; // @16
        for (ListNode *p = head, *q = second; q; p = p->next, q = q->next) { // @17
            if (p->val != q->val) { // @18
                ok = false; // @19
                break; // @20
            }
        }
        slow->next = reverse(second); // @23
        return ok; // @24
    }

    ListNode* reverse(ListNode* p) { // @27 反转从 p 出发的链
        ListNode* prev = nullptr; // @28 已反向的前缀最初为空
        while (p) { // @29
            ListNode* next = p->next; // @30
            p->next = prev; // @31
            prev = p; // @32
            p = next; // @33
        }
        return prev; // @35
    }

    ListNode* list(const vector<int>& a) { // @44 从输入尾部向前构造链表
        ListNode* head = nullptr; // @45 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @46 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @47 在双端队列中直接构造并取得稳定地址
            p->next = head; // @48
            head = p; // @49 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @51
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
return s.isPalindrome(s.list(a));
