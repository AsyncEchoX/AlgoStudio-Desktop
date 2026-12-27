struct ListNode { // @20 节点地址用来区分重复值
    int val; // @21
    ListNode* next = nullptr; // @22 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @23 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) { // @5 移除倒数第 n 个节点
        ListNode dummy(0); // @6 只在当前函数中使用栈上的哨兵
        dummy.next = head; // @7
        ListNode *slow = &dummy, *fast = &dummy; // @8 从同一个哨兵地址出发
        for (int i = 0; i < n; ++i) { // @9
            fast = fast->next; // @10
        }
        while (fast->next) { // @12 快指针到达尾节点时停止
            slow = slow->next; // @13
            fast = fast->next; // @14
        }
        slow->next = slow->next->next; // @16 绕过目标，节点内存随容器一起释放
        return dummy.next; // @17
    }

    ListNode* list(const vector<int>& a) { // @26 从输入尾部向前构造链表
        ListNode* head = nullptr; // @27 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @28 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @29 在双端队列中直接构造并取得稳定地址
            p->next = head; // @30
            head = p; // @31 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @33
    }

    vector<int> values(ListNode* head) { // @36 只在无环结果上沿 next 读值
        vector<int> out; // @37
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @38
        return out; // @39
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
in.check(!a.empty(), "删除前链表不能为空");
int n = in.range(in.num(), 1, int(a.size()));
return s.values(s.removeNthFromEnd(s.list(a), n));
