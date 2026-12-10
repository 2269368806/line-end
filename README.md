# line-end

同一份文件在 Windows 和 Linux 之间传来传去，diff 会整篇都红。先看它到底是 CRLF、LF，还是两种混着。

```powershell
python line_end.py README.md
python line_end.py README.md --to lf -o README.lf.md
```

默认只计数，不改文件。要统一必须写 `-o`，不覆盖原文件。文件头里有空字节就当二进制，不处理。

## 许可

MIT
