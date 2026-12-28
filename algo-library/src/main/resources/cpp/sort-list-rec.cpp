class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* sortList(ListNode* head) { // @5
        if (head == nullptr || head->next == nullptr) { // @6
            return head; // @7
        }
        ListNode* slow = head, *fast = head->next; // @9
        while (fast != nullptr && fast->next != nullptr) { // @10
            slow = slow->next; // @11
            fast = fast->next->next; // @12
        }
        ListNode* right = slow->next; // @14
        slow->next = nullptr; // @15
        ListNode* a = sortList(head); // @16
        ListNode* b = sortList(right); // @17
        ListNode* first = merge(a, b); // @18
        return first; // @19
    }
    ListNode* merge(ListNode* a, ListNode* b) { // @21
        ListNode anchor(0); ListNode* dummy = &anchor; // @22
        ListNode* tail = dummy; // @23
        while (a != nullptr && b != nullptr) { // @24
            if (a->val <= b->val) { // @25
                tail->next = a; // @26
                a = a->next; // @27
            } else { // @28
                tail->next = b; // @29
                b = b->next; // @30
            }
            tail = tail->next; // @32
        }
        tail->next = a == nullptr ? b : a; // @34
        return dummy->next; // @35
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
in.check(a.size() <= 48, "链表最多演示 48 个节点");
return s.values(s.sortList(s.list(a)));
