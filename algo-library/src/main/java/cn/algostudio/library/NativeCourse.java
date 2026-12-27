package cn.algostudio.library;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

/** Language-neutral board data never substitutes for a failing or missing native course. */
public final class NativeCourse {
    private NativeCourse(){}
    private static final String FILE="algostudio-lessons.exe";
    public static Path executable(){
        String override=System.getProperty("algostudio.cpp.runner",System.getenv("ALGOSTUDIO_CPP_RUNNER"));
        if(override!=null&&!override.isBlank())return Path.of(override).toAbsolutePath();
        Path bundled=Path.of(System.getProperty("java.home")).getParent().resolve("cpp").resolve(FILE);
        if(Files.isRegularFile(bundled))return bundled;
        for(String dir:List.of("build/cpp","algo-library/build/cpp","../algo-library/build/cpp")){
            var file=Path.of(dir,FILE).toAbsolutePath().normalize();
            if(Files.isRegularFile(file))return file;
        }
        return bundled;
    }
    public static String run(String id,String input)throws Exception{
        var program=executable();
        if(!Files.isRegularFile(program))throw new FileNotFoundException("找不到 C++ 课程程序，请用 build.cmd 完整构建或重新解压便携版。");
        ProcessBuilder builder=new ProcessBuilder(program.toString(),id).directory(program.getParent().toFile());
        builder.redirectErrorStream(true);
        var env=builder.environment();
        env.keySet().removeIf(k->!Set.of("SYSTEMROOT","WINDIR","TEMP","TMP","SYSTEMDRIVE").contains(k.toUpperCase(Locale.ROOT)));
        String win=System.getenv().getOrDefault("SystemRoot","C:\\Windows");
        env.put("PATH",program.getParent().resolve("bin")+";"+win+"\\System32;"+win);
        var process=builder.start();
        try(var executor=Executors.newVirtualThreadPerTaskExecutor()){
            Future<String> result=executor.submit(()->{
                try(var in=process.getInputStream()){
                    byte[] raw=in.readNBytes(8_388_609);
                    if(raw.length>8_388_608){process.destroyForcibly();throw new IOException("C++ 输出过长，请缩小输入。");}
                    return new String(raw,StandardCharsets.UTF_8).replace("\r\n","\n").replaceFirst("\\n\\z","");
                }
            });
            try{
                try(OutputStream out=process.getOutputStream()){
                    out.write((input+"\n").getBytes(StandardCharsets.UTF_8));
                }
                if(!process.waitFor(8,TimeUnit.SECONDS)) throw new IOException("C++ 课程运行超时，请缩短输入。");
                String text=result.get(3,TimeUnit.SECONDS);
                if(process.exitValue()!=0)throw new IllegalArgumentException("C++ 运行失败（"+process.exitValue()+"）"+text);
                return text;
            }finally{
                if(process.isAlive())process.destroyForcibly();
            }
        }
    }
}
