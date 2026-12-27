package cn.algostudio.core;

import java.util.Map;
public record Call(String name, String args, Map<String,String> locals, int line, String result) {
    public Call { locals=Board.ordered(locals); }
}
