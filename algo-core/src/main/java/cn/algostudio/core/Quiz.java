package cn.algostudio.core;

public record Quiz(String question, String answer, String reason) {
    public boolean accepts(String text) { return norm(answer).equalsIgnoreCase(norm(text)); }
    private static String norm(String s) {
        String clean=s.strip().replaceAll("\\s+","").replace('，',',').replace('−','-')
                .replace('＜','<').replace('＝','=').replace('＞','>');
        return switch(clean){
            case "是","对","正确" -> "true";
            case "否","错","错误" -> "false";
            default -> clean;
        };
    }
}
