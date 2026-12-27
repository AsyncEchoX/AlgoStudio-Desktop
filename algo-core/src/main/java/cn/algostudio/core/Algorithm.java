package cn.algostudio.core;

@FunctionalInterface
public interface Algorithm {
    Trace run(String input) throws Exception;
}
