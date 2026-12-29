class Solution {
public:
    struct ListNode { // 节点保存一个值和一个指向后继的指针
        int val; // 节点的值
        ListNode* next = nullptr; // 尾节点没有后继，next 默认指向空地址 nullptr
        explicit ListNode(int x) : val(x) {} // 通过成员初始化列表设置 val，next 沿用默认初值 nullptr
    };
    ListNode* addTwoNumbers(ListNode* a, ListNode* b) { // @5
        ListNode* head = add(a, b, 0); // @6
        return head; // @7
    }
    ListNode* add(ListNode* a, ListNode* b, int carry) { // @9
        if (a == nullptr && b == nullptr && carry == 0) { // @10
            return nullptr; // @11
        }
        int sum = carry + (a == nullptr ? 0 : a->val) + (b == nullptr ? 0 : b->val); // @13
        ListNode* digit = &nodes.emplace_back(sum % 10); // @14
        ListNode* high = add(a == nullptr ? nullptr : a->next, b == nullptr ? nullptr : b->next, sum / 10); // @15
        digit->next = high; // @16
        return digit; // @17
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
auto b = in.ints();
in.check(a.size() + b.size() <= 40, "两条数字链合计最多 40 位");
for (const auto* row : {&a, &b}) {
    in.check(!row->empty() && (row->size() == 1 || row->back() != 0), "数字链不能为空或带高位零");
    for (int d : *row) in.range(d, 0, 9);
}
auto left = s.list(a);
auto right = s.list(b);
return s.values(s.addTwoNumbers(left, right));
