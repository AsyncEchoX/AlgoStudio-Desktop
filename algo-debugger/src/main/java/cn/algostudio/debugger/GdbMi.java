package cn.algostudio.debugger;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.TimeUnit;

/**
 * Serial MI2 transport. Only the debug worker writes commands. Program stdout and stderr never
 * share these pipes. Library notifications and console chatter cannot be mistaken for a stop.
 */
final class GdbMi implements AutoCloseable {
    private static final String PACKET = "~\"ASFRAME:";
    private final Process debugger;
    private final BufferedReader reader;
    private final BufferedWriter writer;
    private final StringBuilder diagnostics = new StringBuilder();
    private int token;
    private byte[] packet;

    record Response(String record) {
        String field(String name) {
            String match = name + "=\"";
            int pos = -1;
            while ((pos = record.indexOf(match, pos + 1)) != -1) {
                if (pos == 0 || ",{[".indexOf(record.charAt(pos - 1)) >= 0) return quoted(record, pos + match.length());
            }
            return "";
        }
        int number(String name) {
            try { return Integer.parseInt(field(name)); } catch (NumberFormatException ex) { return -1; }
        }
    }

    GdbMi(Process debugger) {
        this.debugger = debugger;
        reader = new BufferedReader(new InputStreamReader(debugger.getInputStream(), StandardCharsets.ISO_8859_1));
        writer = new BufferedWriter(new OutputStreamWriter(debugger.getOutputStream(), StandardCharsets.UTF_8));
        ChildProcesses.worker("gdb-stderr", () -> {
            try (var err = debugger.errorReader(StandardCharsets.UTF_8)) {
                for (String line; (line = err.readLine()) != null;) note(line);
            } catch (IOException ignored) { }
        });
    }

    private synchronized void note(String line) {
        if (line.length() > 1500) line = line.substring(0, 1500);
        if (diagnostics.length() > 3500) diagnostics.delete(0, 1500);
        diagnostics.append(line).append('\n');
    }
    private synchronized String notes() { return diagnostics.toString().strip(); }

    Response command(String text) throws IOException { return request(text, false); }
    Response execute(String text) throws IOException { return request(text, true); }
    void console(String statement) throws IOException {
        command("-interpreter-exec console \"" + statement.replace("\\", "\\\\").replace("\"", "\\\"") + "\"");
    }
    byte[] inspect() throws IOException {
        packet = null;
        console("python algostudio_snapshot()");
        if (packet == null) throw new IOException("GDB 没有返回调试快照。" + notes());
        return packet;
    }

    private Response request(String text, boolean running) throws IOException {
        if (text.indexOf('\n') >= 0 || text.indexOf('\r') >= 0) throw new IOException("无效的调试命令。");
        String id = Integer.toString(++token);
        writer.write(id); writer.write(text); writer.newLine(); writer.flush();
        String prefix = id + "^";
        for (String line; (line = reader.readLine()) != null;) {
            if (line.startsWith(prefix + "error")) {
                String error = new Response(line).field("msg");
                throw new IOException(error + (notes().isBlank() ? "" : "\n" + notes()));
            }
            if (line.startsWith(PACKET)) {
                int end = line.indexOf('\\', PACKET.length());
                if (end < 0) end = line.indexOf('"', PACKET.length());
                if (end <= PACKET.length() || end > 2_000_000) throw new IOException("GDB 快照长度异常。");
                packet = Base64.getDecoder().decode(line.substring(PACKET.length(), end));
            } else if (line.startsWith("&\"")) {
                note(quoted(line, 2));
            } else if (running ? line.startsWith("*stopped") : line.startsWith(prefix)) {
                return new Response(line);
            }
        }
        throw new EOFException("GDB 已断开连接。" + notes());
    }

    private static String quoted(String line, int start) {
        var bytes = new ByteArrayOutputStream();
        for (int i = start; i < line.length(); i++) {
            char c = line.charAt(i);
            if (c == '"') break;
            if (c != '\\' || i + 1 == line.length()) { bytes.write(c); continue; }
            c = line.charAt(++i);
            if (c >= '0' && c <= '7') {
                int value = c - '0';
                for (int j = 0; j < 2 && i + 1 < line.length(); j++) {
                    int next = line.charAt(i + 1) - '0';
                    if (next < 0 || next >= 8) break;
                    value = value * 8 + next; i++;
                }
                bytes.write(value);
            } else bytes.write(switch (c) {
                case 'n' -> '\n';
                case 'r' -> '\r';
                case 't' -> '\t';
                case 'e' -> 27;
                default -> c;
            });
        }
        return bytes.toString(StandardCharsets.UTF_8);
    }

    @Override public void close() {
        if (debugger.isAlive()) {
            try {
                writer.write("-gdb-exit\n"); writer.flush();
                if (!debugger.waitFor(700,TimeUnit.MILLISECONDS)) ChildProcesses.terminate(debugger);
            } catch (InterruptedException ex) { Thread.currentThread().interrupt(); }
            catch (IOException ignored) { }
        }
        if (debugger.isAlive()) ChildProcesses.terminate(debugger);
        try { writer.close(); } catch (IOException ignored) { }
        try { reader.close(); } catch (IOException ignored) { }
    }
}
