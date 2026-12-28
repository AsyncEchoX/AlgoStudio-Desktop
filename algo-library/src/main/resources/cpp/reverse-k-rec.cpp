class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* reverseKGroup(ListNode* head, int k) { // @5
        ListNode* end = head; // @6
        for (int i = 0; i < k; i++) { // @7
            if (end == nullptr) { // @8
                return head; // @9
            }
            end = end->next; // @11
        }
        ListNode* p = head, *prev = nullptr; // @13
        while (p != end) { // @14
            ListNode* next = p->next; // @15
            p->next = prev; // @16
            prev = p; // @17
            p = next; // @18
        }
        ListNode* suffix = reverseKGroup(end, k); // @20
        head->next = suffix; // @21
        return prev; // @22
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
in.check(!a.empty(), "请至少输入一个节点");
int k = in.range(in.num(), 1, int(a.size()));
return s.values(s.reverseKGroup(s.list(a), k));
