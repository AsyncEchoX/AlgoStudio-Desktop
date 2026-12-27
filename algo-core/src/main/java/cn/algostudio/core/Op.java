package cn.algostudio.core;

public enum Op {
    START("准备"), COMMAND("执行操作"), READ("读取"), WRITE("写入"), COMPARE("比较"), SWAP("交换"), MOVE_POINTER("移动指针"),
    UPDATE_VARIABLE("更新变量"), ENTER_LOOP("进入循环"), EXIT_LOOP("退出循环"), ENTER_FUNCTION("进入函数"),
    RETURN_FUNCTION("函数返回"), PUSH("入栈"), POP("出栈"), ENQUEUE("入队"), DEQUEUE("出队"),
    VISIT_NODE("访问节点"), UPDATE_EDGE("改变连接"), UPDATE_DP("计算状态"), SELECT_RANGE("选定区间"),
    BACKTRACK("回溯"), OUTPUT("输出"), PRUNE("剪枝"), INSERT("插入"), DELETE("删除");
    public final String label;
    Op(String label) { this.label = label; }
}
