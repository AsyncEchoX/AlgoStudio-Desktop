package cn.algostudio.core;

import java.util.List;

/** Shared by the course player, side-by-side comparisons and the debugger. */
public final class PlaybackRates {
    private PlaybackRates() {}

    public static final List<Double> VALUES = List.of(.25, .5, .75, 1., 1.5, 2., 4., 8.);

    public static String label(double factor) {
        return (factor == Math.floor(factor) ? Integer.toString((int) factor) : Double.toString(factor)) + "×";
    }
}
