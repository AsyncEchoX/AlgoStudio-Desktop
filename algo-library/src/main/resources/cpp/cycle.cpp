struct ListNode { // @17 节点地址用来区分重复值
    int val; // @18
    ListNode* next = nullptr; // @19 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @20 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    bool hasCycle(ListNode* head) { // @5 判断链表是否有环
        ListNode *slow = head, *fast = head; // @6 一开始两个指针同站在表头
        while (fast && fast->next) { // @7 短路求值确保能安全读取两步
            slow = slow->next; // @8
            fast = fast->next->next; // @9
            if (slow == fast) { // @10 比较节点地址，重复值不会导致误判
                return true; // @11
            }
        }
        return false; // @14
    }

    ListNode* list(const vector<int>& a) { // @23 从输入尾部向前构造链表
        ListNode* head = nullptr; // @24 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @25 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @26 在双端队列中直接构造并取得稳定地址
            p->next = head; // @27
            head = p; // @28 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @30
    }

    ListNode* cycle(const vector<int>& a, int pos) { // @33 先建立无环链表，再按位置补回边
        ListNode* head = list(a); // @34
        if (pos < 0) return head; // @35
        ListNode *entry = head, *tail = head; // @36 两个指针都从表头出发
        for (int i = 0; i < pos; ++i) entry = entry->next; // @37
        while (tail->next) tail = tail->next; // @38
        tail->next = entry; // @39 只连最后一条边，环中的节点由容器统一管理
        return head; // @40
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
int pos = in.range(in.num(), -1, int(a.size()) - 1);
auto h = s.cycle(a, pos);
return s.hasCycle(h);
