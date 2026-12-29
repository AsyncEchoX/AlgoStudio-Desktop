class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* detectCycle(ListNode* head) { // @5
        ListNode* slow = head, *fast = head; // @6
        while (fast != nullptr && fast->next != nullptr) { // @7
            slow = slow->next; // @8
            fast = fast->next->next; // @9
            if (slow != fast) continue; // @10
            int length = 1; // @11
            for (ListNode* p = slow->next; p != slow; p = p->next) { // @12
                length++; // @13
            }
            ListNode* lead = head; // @15
            for (int i = 0; i < length; i++) { // @16
                lead = lead->next; // @17
            }
            while (lead != head) { // @19
                head = head->next; // @20
                lead = lead->next; // @21
            }
            return head; // @23
        }
        return nullptr; // @25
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

    ListNode* cycle(const vector<int>& a, int pos) { // 先建立无环链表，再按位置补回边
        ListNode* head = list(a); // 先建无环链
        if (pos < 0) return head; // −1 表示尾节点没有后继
        ListNode *entry = head, *tail = head; // 两个指针都从表头出发
        for (int i = 0; i < pos; ++i) entry = entry->next; // 找到指定下标
        while (tail->next) tail = tail->next; // 最后一项的后继原本为空
        tail->next = entry; // 只连最后一条边，环中的节点由容器统一管理
        return head; // 不把 pos 传给判环方法
    }

    int indexOf(ListNode* head, ListNode* entry) { // 把入口地址转成从头开始的下标
        if (!entry) return -1; // 先处理无环
        int i = 0; // 头的下标为 0
        while (head != entry) { head = head->next; ++i; } // 入口一定可达
        return i; // 对应原始下标
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表最多演示 48 个节点");
int pos = in.range(in.num(), -1, int(a.size()) - 1);
auto h = s.cycle(a, pos);
return s.indexOf(h, s.detectCycle(h));
