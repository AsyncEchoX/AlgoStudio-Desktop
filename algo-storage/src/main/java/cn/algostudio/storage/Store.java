package cn.algostudio.storage;

import com.google.gson.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.sql.*;
import java.time.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.Consumer;

/**
 * Durable, namespaced state with read-through startup and a single ordered writer.
 * Each change appears in memory immediately. A restore is a validated, serialized transaction.
 */
public final class Store implements AutoCloseable {
    public static final List<String> LEVELS=List.of("未学习","已看懂","能跟着写","能独立完成","能独立讲解");
    private static final int FORMAT=1;
    private static final String UPSERT="INSERT INTO records(domain,id,body) VALUES(?,?,?) "+
            "ON CONFLICT(domain,id) DO UPDATE SET body=excluded.body";
    private static final Gson JSON=new GsonBuilder().disableHtmlEscaping().setPrettyPrinting().create();
    private final Connection db;
    private final Map<String,Map<String,String>> data=new TreeMap<>();
    private final ExecutorService writer=Executors.newSingleThreadExecutor(r->{
        Thread t=new Thread(r,"学习数据写入");
        t.setDaemon(true);
        return t;
    });
    private volatile String failure="";
    private volatile Consumer<String> error=System.err::println;
    private final Path path;
    private boolean closing;
    public static Path directory(){
        String override=System.getProperty("algostudio.home");
        if(override!=null&&!override.isBlank())return Path.of(override);
        return Path.of(System.getenv().getOrDefault("LOCALAPPDATA",System.getProperty("user.home")),"AlgoStudio");
    }
    public Store(Path file) throws SQLException,IOException {
        path=file.toAbsolutePath().normalize();
        Files.createDirectories(path.getParent());
        db=DriverManager.getConnection("jdbc:sqlite:"+path);
        try(Statement st=db.createStatement()){
            st.execute("PRAGMA busy_timeout=5000");
            st.execute("PRAGMA journal_mode=WAL");
            st.execute("PRAGMA synchronous=FULL");
            st.execute("CREATE TABLE IF NOT EXISTS records(domain TEXT NOT NULL,id TEXT NOT NULL,body TEXT NOT NULL,"+
                    "PRIMARY KEY(domain,id)) WITHOUT ROWID");
            try(ResultSet rs=st.executeQuery("SELECT domain,id,body FROM records")){
                while(rs.next()) data.computeIfAbsent(rs.getString(1),k->new TreeMap<>()).put(rs.getString(2),rs.getString(3));
            }
        }
    }
    public Path path(){return path;}
    public void onError(Consumer<String> callback){error=callback;}
    public String failure(){return failure;}
    public synchronized String get(String domain,String id,String fallback){
        return data.getOrDefault(domain,Map.of()).getOrDefault(id,fallback);
    }
    public String get(String domain,String id){return get(domain,id,"");}
    public boolean flag(String domain,String id){return Boolean.parseBoolean(get(domain,id));}
    public long number(String domain,String id,long fallback){
        try{return Long.parseLong(get(domain,id));}catch(Exception ex){return fallback;}
    }
    public double real(String domain,String id,double fallback){
        try{double n=Double.parseDouble(get(domain,id));return Double.isFinite(n)?n:fallback;}
        catch(Exception ex){return fallback;}
    }
    public synchronized Map<String,String> entries(String domain){
        return Map.copyOf(data.getOrDefault(domain,Map.of()));
    }
    public synchronized void put(String domain,String id,Object val){
        if(closing)throw new IllegalStateException("学习数据已关闭");
        String body=Objects.requireNonNull(val).toString();
        String old=data.computeIfAbsent(domain,k->new TreeMap<>()).put(id,body);
        if(body.equals(old)&&failure.isEmpty())return;
        writer.execute(()->{
            try(var p=db.prepareStatement(UPSERT)){
                bind(p,domain,id,body); p.executeUpdate();
            }catch(SQLException e){
                failure="无法写入学习数据，建议立即备份。"+e.getMessage();
                error.accept(failure);
            }
        });
    }
    private static void bind(PreparedStatement p,String domain,String id,String value)throws SQLException{
        p.setString(1,domain);p.setString(2,id);p.setString(3,value);
    }
    public synchronized long increment(String domain,String id,long inc){
        long count=number(domain,id,0)+inc;
        put(domain,id,count);
        return count;
    }
    public int mastery(String id){return Math.clamp(number("mastery",id,0),0,4);}
    public void reviewed(String id,int days){
        if(days<=0||days>3650)throw new IllegalArgumentException("复习间隔应在 1 至 3650 天内");
        put("review",id,LocalDate.now().plusDays(days));
    }
    public boolean due(String id){
        try{return !LocalDate.parse(get("review",id)).isAfter(LocalDate.now());}catch(Exception e){return false;}
    }
    public void wrong(String id,String description){
        long n=increment("miss",id,1);
        put("error",id+"#"+n,LocalDate.now()+" · "+description);
        if(get("review",id).isBlank()){
            put("repeat",id,0);reviewed(id,Plan.intervals(this)[0]);
        }
    }
    public void completed(String id){
        increment("solved",id,1);
        if(mastery(id)<3)put("mastery",id,3);
    }
    private record Backup(int version,String savedAt,Map<String,Map<String,String>> records){}
    public synchronized String json(){
        return JSON.toJson(new Backup(FORMAT,Instant.now().toString(),data));
    }
    public static void atomicWrite(Path target,String text)throws IOException{
        Path dest=target.toAbsolutePath().normalize();
        Files.createDirectories(dest.getParent());
        Path tmp=Files.createTempFile(dest.getParent(),"algo-",".writing");
        try {
            Files.writeString(tmp,text,StandardCharsets.UTF_8);
            try {Files.move(tmp,dest,StandardCopyOption.REPLACE_EXISTING,StandardCopyOption.ATOMIC_MOVE);}
            catch(AtomicMoveNotSupportedException e){Files.move(tmp,dest,StandardCopyOption.REPLACE_EXISTING);}
        } finally { Files.deleteIfExists(tmp); }
    }
    public void export(Path target,String text)throws IOException{
        Path dest=target.toAbsolutePath().normalize();
        for(String suffix:List.of("","-wal","-shm","-journal")){
            Path file=path.resolveSibling(path.getFileName().toString()+suffix);
            if(dest.equals(file)||(Files.exists(dest)&&Files.exists(file)&&Files.isSameFile(dest,file)))
                throw new IOException("不能覆盖正在使用的数据库及其日志。请选择其他文件。");
        }
        atomicWrite(dest,text);
    }
    public void backup(Path target)throws IOException{
        export(target,json());
    }
    private static Backup parse(Path file)throws IOException{
        if(Files.size(file)>64*1024*1024L)throw new IOException("备份超过 64 MB。");
        Backup backup;
        try {backup=JSON.fromJson(Files.readString(file),Backup.class);}
        catch(Exception e) {throw new IOException("备份内容无法识别，请选择 AlgoStudio 的 JSON 文件。",e);}
        if(backup==null||backup.version!=FORMAT||backup.records==null||backup.records.size()>200)
            throw new IOException("备份版本或结构不匹配。");
        for(var group:backup.records.entrySet()){
            if(!group.getKey().matches("[A-Za-z0-9._-]{1,80}")||group.getValue()==null||group.getValue().size()>200000)
                throw new IOException("备份数据分组不合法。");
            for(var kv:group.getValue().entrySet())
                if(kv.getKey()==null||kv.getKey().length()>400||kv.getValue()==null||kv.getValue().length()>4_000_000)
                    throw new IOException("备份中存在无效字段。");
        }
        try {
            var intervals=backup.records.getOrDefault("prefs",Map.of()).get("intervals");
            if(intervals!=null)Plan.parse(intervals);
            for(String value:backup.records.getOrDefault("repeat",Map.of()).values()){
                int stage=Integer.parseInt(value);
                if(stage<0||stage>10)throw new IllegalArgumentException();
            }
            for(String key:backup.records.getOrDefault("error",Map.of()).keySet()){
                if(key.indexOf('#')<=0||Long.parseLong(key.substring(key.indexOf('#')+1))<1)throw new IllegalArgumentException();
            }
        } catch(IllegalArgumentException e){
            throw new IOException("备份中的复习间隔或错题编号无效。",e);
        }
        return backup;
    }
    public void restore(Path file)throws IOException {
        Backup snapshot=parse(file);
        synchronized(this){
            if(closing)throw new IOException("学习数据已关闭。");
            backup(path.resolveSibling("restore-safety-"+System.currentTimeMillis()+".json"));
            Future<?> transaction=writer.submit(()->{
                db.setAutoCommit(false);
                try (var remove=db.createStatement();var insert=db.prepareStatement(UPSERT)){
                    remove.executeUpdate("DELETE FROM records");
                    for(var group:snapshot.records.entrySet())for(var kv:group.getValue().entrySet()){
                        bind(insert,group.getKey(),kv.getKey(),kv.getValue());insert.addBatch();
                    }
                    insert.executeBatch();db.commit();
                } catch(Exception e) {
                    db.rollback();throw e;
                } finally {db.setAutoCommit(true);}
                return null;
            });
            await(transaction);
            data.clear();
            snapshot.records.forEach((domain,map)->data.put(domain,new TreeMap<>(map)));
            failure="";
        }
    }
    private static void await(Future<?> f)throws IOException{
        try {f.get();}catch(InterruptedException e){Thread.currentThread().interrupt();throw new IOException("操作被中断。",e);}
        catch(ExecutionException e){throw new IOException("数据库操作失败。"+e.getCause().getMessage(),e.getCause());}
    }
    public void flush()throws IOException {
        await(writer.submit(()->{}));
        if(!failure.isBlank())throw new IOException(failure);
    }
    @Override public void close()throws IOException{
        synchronized(this){if(closing)return;closing=true;}
        try {flush();}finally{
            writer.shutdown();
            try{db.close();}catch(SQLException e){throw new IOException(e);}
        }
    }
}
