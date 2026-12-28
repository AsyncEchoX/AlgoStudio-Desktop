class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    void reorderList(ListNode* head) { // @5
        if (head == nullptr || head->next == nullptr) { // @6
            return; // @7
        }
        ListNode* slow = head; // @9
        ListNode* fast = head; // @10
        while (fast->next != nullptr && fast->next->next != nullptr) { // @11
            slow = slow->next; // @12
            fast = fast->next->next; // @13
        }
        ListNode* cur = slow->next; // @15
        slow->next = nullptr; // @16
        ListNode* back = nullptr; // @17
        while (cur != nullptr) { // @18
            ListNode* next = cur->next; // @19
            cur->next = back; // @20
            back = cur; // @21
            cur = next; // @22
        }
        ListNode* front = head; // @24
        while (back != nullptr) { // @25
            ListNode* a = front->next; // @26
            ListNode* b = back->next; // @27
            front->next = back; // @28
            back->next = a; // @29
            front = a; // @30
            back = b; // @31
        }
        return; // @33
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
in.check(a.size()<=48,"最多 48 个节点");
auto head = s.list(a);
s.reorderList(head);
return s.values(head);
