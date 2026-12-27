class Solution {
public:
    struct ListNode { // @17 节点保存一个值和一个指向后继的指针
        int val; // @18
        ListNode* next = nullptr; // @19 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // @20 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    
    ListNode* reverseList(ListNode* head) { // @5
        ListNode* prev = nullptr; // @6 原来的头将成为尾，所以第一条新边指向空指针
        ListNode* cur = head; // @7
        while (cur != nullptr) { // @8
            ListNode* next = cur->next; // @9
            cur->next = prev; // @10
            prev = cur; // @11
            cur = next; // @12
        }
        return prev; // @14
    }
    
    deque<ListNode> nodes; // 节点由双端队列拥有，尾部追加不会使已有节点的地址失效
    ListNode* list(const vector<int>& values) { // @23
        ListNode* head = nullptr; // @24
        for (int i = int(values.size()) - 1; i >= 0; --i) { // @25
            ListNode* node = &nodes.emplace_back(values[i]); // @26
            node->next = head; // @27
            head = node; // @28 令 head 指向新建节点，下一次在它前面插入
        }
        return head; // @30 返回新链的首节点指针，输入为空时返回 nullptr
    }
    vector<int> values(ListNode* head) { // @33
        vector<int> ans; // @34
        for (; head; head = head->next) ans.push_back(head->val); // @35 head 非空时收集节点值并前进，遇到 nullptr 即停止
        return ans; // @36
    }
};
%%
auto a = in.ints();
in.check(a.size() <= 48, "链表演示最多 48 个节点");
return s.values(s.reverseList(s.list(a)));
