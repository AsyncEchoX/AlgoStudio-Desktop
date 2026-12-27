package cn.algostudio.core;

import java.util.*;
/** Materialized historical view. line and number are one-based; quiz predicts this event from the preceding event. */
public record Frame(int number, int line, Op op, String explanation, Board board,
                    Map<String,String> vars, List<Call> stack, Call returned, Quiz quiz, Stats stats) {
    public Frame { vars = Board.ordered(vars); stack = List.copyOf(stack); }
}
