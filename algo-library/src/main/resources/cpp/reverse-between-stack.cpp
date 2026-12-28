class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* reverseBetween(ListNode* head, int left, int right) { // @5
        ListNode guard(0); ListNode* dummy = &guard; // @6
        dummy->next = head; // @7
        ListNode* tail = dummy; // @8
        for (int i = 1; i < left; i++) { // @9
            tail = tail->next; // @10
        }
        vector<ListNode*> st; // @12
        ListNode* p = tail->next; // @13
        for (int i = left; i <= right; i++) { // @14
            st.push_back(p); // @15
            p = p->next; // @16
        }
        while (!st.empty()) { // @18
            ListNode* node = st.back(); st.pop_back(); // @19
            node->next = nullptr; // @20
            tail->next = node; // @21
            tail = node; // @22
        }
        tail->next = p; // @24
        return dummy->next; // @25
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
auto a = in.ints(), p = in.ints();
in.check(a.size()<=48 && p.size()==2 && p[0]>=1 && p[0]<=p[1] && p[1]<=int(a.size()), "区间或链长不合法");
return s.values(s.reverseBetween(s.list(a),p[0],p[1]));
