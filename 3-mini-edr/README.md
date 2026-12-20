# Detta är en README för uppgift nr.3 i Applied Script.

Denna övning syftade till att testa mitt AV och EDR system genom att skapa en fil och skriva
och läsa en fil som är en känd malware fil. 

Vi arbetar i windows powershell och använder oss av Python. 

Syftet med övningen är att undersöka hur vårt system kommer att reagera på kända malware signaturer och ser hur och vad den gör när detta kommer in i systemet, använder systemet karantän eller tas filen bort helt direkt?

I testet så mäter vi AV/EDR responsen mot kända signaturer med säker felhantering.

Vi hämtar ut säkerhetsloggar via powershell och Event Viewer.

När vi genomförde testet så satte Microsoft Defender testfilen AV_TEST_NOT_DANGEROUS.txt i karantän. Filen skapades av skriptet.



## Så körs skripten

```powershell
python .\av-test.py
.\get-telemetry.ps1
```

## Resultat

- **Hotnamn:** Virus:DOS/EICAR_Test_File
- **Åtgärd:** Quarantine
- **Event ID:** 1116 (upptäckt) och 1117 (åtgärd vidtagen)

## Skärmdump

![dump](dump.png)


