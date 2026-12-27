using System;

internal static class Scope {
    internal const string MutexName = @"Local\AlgoStudio-UserSetup-79325ce3";
    internal const string RegBase = @"Software\Microsoft\Windows\CurrentVersion\Uninstall";
    internal const string RegName = "AlgoStudio";
    internal static readonly string Programs = System.IO.Path.Combine(
        Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"Programs");

    internal static string[] LinkDirectories() {
        return new [] {
            Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory,Environment.SpecialFolderOption.Create),
            Environment.GetFolderPath(Environment.SpecialFolder.Programs,Environment.SpecialFolderOption.Create)
        };
    }
}