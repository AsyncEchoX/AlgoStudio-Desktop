package cn.algostudio.core;

public interface Trace {
    int size();
    Frame at(int index);
    String result();
    default Frame last() { return at(size()-1); }
}
