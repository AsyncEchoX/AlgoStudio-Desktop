package cn.algostudio.storage;

import org.junit.jupiter.api.*;
import org.junit.jupiter.api.io.TempDir;
import java.time.LocalDate;
import java.nio.file.*;
import java.io.IOException;
import static org.junit.jupiter.api.Assertions.*;

class StoreTest {
    @TempDir Path dir;
    @Test void survivesRestartAndBackup()throws Exception{
        Path db=dir.resolve("离线 学习.db"),backup=dir.resolve("备份.json");
        try(Store s=new Store(db)){
            s.put("notes","jump2","i 是扫描位置\n不是落点 🖊");
            for(int i=0;i<150;i++)s.put("draft","binary","class Solution"+i);
            s.put("fav","jump2",true);
            s.wrong("jump2","测试记录");
            s.completed("jump2");
            s.put("prefs","intervals","1,2,7");
            s.reviewed("jump2",3);
            s.put("planText","1","手写二分");
            s.put("divider","code",.423);
            s.backup(backup);
        }
        try(Store s=new Store(db)){
            assertEquals("class Solution149",s.get("draft","binary"));
            assertTrue(s.flag("fav","jump2"));
            assertEquals("i 是扫描位置\n不是落点 🖊",s.get("notes","jump2"));
            assertEquals(3,s.mastery("jump2"));
            assertEquals(.423,s.real("divider","code",0));
            assertEquals("手写二分",s.get("planText","1"));
            assertEquals(LocalDate.now().plusDays(3).toString(),s.get("review","jump2"));
            assertEquals(1,s.number("miss","jump2",0));
            s.put("notes","jump2","修改内容");
            s.put("notes","new","新内容");
            s.restore(backup);
            assertTrue(s.get("notes","new").isEmpty());
            assertArrayEquals(new int[]{1,2,7},Plan.intervals(s));
        }
        try(var list=Files.list(dir)){
            assertTrue(list.anyMatch(p->p.getFileName().toString().startsWith("restore-safety-")));
        }
        try(Store s=new Store(db)){
            assertEquals("i 是扫描位置\n不是落点 🖊",s.get("notes","jump2"));
            assertEquals(1,s.number("solved","jump2",0));
        }
    }
    @Test void invalidRestoreDoesNotChangeRecords()throws Exception{
        try(Store s=new Store(dir.resolve("test.db"))){
            s.put("notes","a","不会丢失");
            for(String json:new String[]{"invalid","{}","{\"version\":1,\"records\":{\"null\":null}}"}) {
                Path tmp=Files.writeString(dir.resolve("tmp.json"),json);
                assertThrows(IOException.class,()->s.restore(tmp));
                assertEquals("不会丢失",s.get("notes","a"));
            }
            assertThrows(IOException.class,()->s.backup(s.path()));
        }
    }
    @Test void exportProtectsDatabaseAndPreferencesPersist()throws Exception{
        Path file=dir.resolve("learning.db");
        try(Store s=new Store(file)){
            s.put("prefs","theme","米色");
            s.put("prefs","cpp",true);
            s.put("draft","binary.cpp","// 独立草稿");
            s.flush();
            for(String suffix:java.util.List.of("","-shm","-wal","-journal"))
                assertThrows(IOException.class,()->s.export(dir.resolve("learning.db"+suffix),"wrong target"));
            s.export(dir.resolve("笔记.md"),"新笔记");
            assertEquals("新笔记",Files.readString(dir.resolve("笔记.md")));
        }
        try(Store s=new Store(file)){
            assertTrue(s.flag("prefs","cpp"));
            assertEquals("米色",s.get("prefs","theme"));
            assertEquals("// 独立草稿",s.get("draft","binary.cpp"));
        }
    }
    @Test void customReviewScheduleAndDamagedProfiles()throws Exception{
        try(Store s=new Store(dir.resolve("reviews.db"))){
            s.put("prefs","intervals","4,10,21");
            s.wrong("binary","错过左边界");
            assertEquals(LocalDate.now().plusDays(4).toString(),s.get("review","binary"));
            s.reviewed("binary",10);
            s.wrong("binary","再次练习");
            assertEquals(LocalDate.now().plusDays(10).toString(),s.get("review","binary"));
            for(String body:java.util.List.of("\"prefs\":{\"intervals\":\"NaN\"}","\"error\":{\"binary#abc\":\"x\"}","\"repeat\":{\"binary\":\"-2\"}")){
                Path f=Files.writeString(dir.resolve("bad.json"),"{\"version\":1,\"records\":{"+body+"}}");
                assertThrows(IOException.class,()->s.restore(f));
                assertEquals(2,s.number("miss","binary",0));
            }
        }
    }
    @Test void planAndSchedule(){
        assertEquals(42,Plan.DEFAULT.size());
        assertTrue(Plan.DEFAULT.subList(35,42).stream().allMatch(s->s.contains("集中复测")));
        assertArrayEquals(new int[]{1,3,7,14,30},Plan.parse("30 14,7,3，1,3"));
        assertThrows(IllegalArgumentException.class,()->Plan.parse("1,0"));
        assertThrows(IllegalArgumentException.class,()->Plan.parse("-1,3"));
    }
}