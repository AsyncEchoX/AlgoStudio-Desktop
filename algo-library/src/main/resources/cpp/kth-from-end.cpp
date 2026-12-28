class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* trainingPlan(ListNode* head, int cnt) { // @5
        ListNode* fast = head; // @6
        ListNode* slow = head; // @7
        for (int gap = 0; gap < cnt; gap++) { // @8
            fast = fast->next; // @9
        }
        while (fast != nullptr) { // @11
            fast = fast->next; // @12
            slow = slow->next; // @13
        }
        return slow; // @15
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
};
%%
auto a = in.ints();
in.check(!a.empty() && a.size()<=100,"请输入 1 到 100 个节点");
int k = in.range(in.num(),1,a.size());
return s.trainingPlan(s.list(a),k)->val;
