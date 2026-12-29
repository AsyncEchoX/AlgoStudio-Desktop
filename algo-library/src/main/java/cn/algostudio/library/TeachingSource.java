package cn.algostudio.library;

/** Identical implementations share language-specific teaching notes, never a question or its progress. */
final class TeachingSource {
    private TeachingSource() {}
    static String of(String id) {
        return switch (id) {
            case "array-order-heap" -> "heap-sort";
            case "array-order-merge" -> "merge";
            case "array-order-quick" -> "quick";
            case "ct125-queue-costly" -> "queue-costly";
            case "ct125-two-stack-queue" -> "two-stack-queue";
            case "ct155-max-sub-divide" -> "max-sub-divide";
            case "ct155-max-sub-enum" -> "max-sub-enum";
            case "ct155-max-sub-prefix" -> "max-sub-prefix";
            case "ct155-max-subarray" -> "max-subarray";
            case "ct165-matrix-rows" -> "matrix-rows";
            case "ct165-matrix-split" -> "matrix-split";
            case "ct165-search-matrix-ii" -> "search-matrix-ii";
            case "ct198-spiral-matrix" -> "spiral-matrix";
            case "ct198-spiral-turn" -> "spiral-turn";
            case "ct199-invert" -> "invert";
            case "ct199-invert-dfs" -> "invert-dfs";
            case "ct199-invert-stack" -> "invert-stack";
            case "ct207-add-lists" -> "add-lists";
            case "ct207-add-lists-rec" -> "add-lists-rec";
            case "ct209-majority-divide" -> "majority-divide";
            case "ct209-majority-element" -> "majority-element";
            case "ct209-majority-map" -> "majority-map";
            case "ct209-majority-sort" -> "majority-sort";
            case "ct220-intersection" -> "intersection";
            case "ct220-intersection-length" -> "intersection-length";
            case "ct220-intersection-set" -> "intersection-set";
            case "ct239-path-sum-list" -> "path-sum-list";
            case "ct239-paths-bfs" -> "paths-bfs";
            case "ct251-unique" -> "unique";
            case "ct251-unique-enum" -> "unique-enum";
            case "ct251-unique-set" -> "unique-set";
            case "ct287-zigzag-deque" -> "zigzag-deque";
            case "ct287-zigzag-dfs" -> "zigzag-dfs";
            case "ct287-zigzag-level" -> "zigzag-level";
            case "ct298-reverse" -> "reverse";
            case "ct298-reverse-rec" -> "reverse-rec";
            case "ct298-reverse-stack" -> "reverse-stack";
            case "ct302-copy-interleaved" -> "copy-interleaved";
            case "ct302-random-copy" -> "random-copy";
            case "ct318-stack-sequence-inplace" -> "stack-sequence-inplace";
            case "ct318-stack-sequence-read" -> "stack-sequence-read";
            case "ct319-build-tree" -> "build-tree";
            case "ct319-build-tree-scan" -> "build-tree-scan";
            case "ct319-build-tree-stack" -> "build-tree-stack";
            case "ct322-lru" -> "lru";
            case "ct322-lru-order" -> "lru-order";
            case "ct322-lru-time" -> "lru-time";
            case "ct341-rotate-buffer" -> "rotate-buffer";
            case "ct341-rotate-image" -> "rotate-image";
            case "ct341-rotate-layer" -> "rotate-layer";
            case "ct367-digit-one-cycles" -> "digit-one-cycles";
            case "ct367-digit-one-tight" -> "digit-one-tight";
            case "ct370-word-search" -> "word-search";
            case "ct370-word-search-mask" -> "word-search-mask";
            case "ct371-break-best-split" -> "break-best-split";
            case "ct371-break-threes" -> "break-threes";
            case "ct406-window-block" -> "window-block";
            case "ct406-window-heap" -> "window-heap";
            case "ct406-window-max" -> "window-max";
            case "ct406-window-slow" -> "window-slow";
            case "ct426-merge-lists" -> "merge-lists";
            case "ct426-merge-lists-rec" -> "merge-lists-rec";
            case "ct428-median-sorted" -> "median-sorted";
            case "ct428-stream-median" -> "stream-median";
            case "ct452-stock-once" -> "stock-once";
            case "ct452-stock-once-dp" -> "stock-once-dp";
            case "ct452-stock-once-enum" -> "stock-once-enum";
            case "ct496-hamming-clear" -> "hamming-clear";
            case "ct496-hamming-mask" -> "hamming-mask";
            case "ct499-reverse-words" -> "reverse-words";
            case "ct499-words-flip" -> "words-flip";
            case "ct499-words-split" -> "words-split";
            case "ct503-regex-row" -> "regex-row";
            case "ct503-regex-cache" -> "regex-cache";
            case "ct513-parse-int" -> "parse-int";
            case "ct513-atoi-state" -> "atoi-state";
            default -> id;
        };
    }
}
