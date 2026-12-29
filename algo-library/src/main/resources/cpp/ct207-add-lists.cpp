struct ListNode { // @25 节点地址用来区分重复值
    int val; // @26
    ListNode* next = nullptr; // @27 后继指针默认为空
    explicit ListNode(int x) : val(x) {} // @28 用构造函数初始化节点值
};

class Solution {
    deque<ListNode> nodes; // 在尾部构造节点，已有地址保持有效，退出时统一释放内存
public:
    ListNode* addTwoNumbers(ListNode* a, ListNode* b) { // @5 低位到高位进行竖式加法
        ListNode dummy(0), *tail = &dummy; // @6 哨兵单独保存在栈上
        int carry = 0; // @7
        while (a || b || carry) { // @8
            int sum = carry; // @9
            if (a) { // @10
                sum += a->val; // @11
                a = a->next; // @12
            }
            if (b) { // @14
                sum += b->val; // @15
                b = b->next; // @16
            }
            tail->next = &nodes.emplace_back(sum % 10); // @18 新建保存当前位的结果节点
            tail = tail->next; // @19
            carry = sum / 10; // @20
        }
        return dummy.next; // @22
    }

    ListNode* list(const vector<int>& a) { // @31 从输入尾部向前构造链表
        ListNode* head = nullptr; // @32 空数组对应空链表
        for (int i = int(a.size()) - 1; i >= 0; --i) { // @33 逆序头插保持输入顺序
            ListNode* p = &nodes.emplace_back(a[i]); // @34 在双端队列中直接构造并取得稳定地址
            p->next = head; // @35
            head = p; // @36 将头指针 head 更新为刚接入的节点地址 p
        }
        return head; // @38
    }

    vector<int> values(ListNode* head) { // @41 只在无环结果上沿 next 读值
        vector<int> out; // @42
        for (ListNode* p = head; p; p = p->next) out.push_back(p->val); // @43
        return out; // @44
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
