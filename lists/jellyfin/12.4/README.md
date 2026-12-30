# Jellyfin 12.4

The cryptography in the source of [Jellyfin](https://github.com/jellyfin/jellyfin) 12.4, listed with [qnsqy-cbom](https://github.com/quantumsequrity/qnsqy-cbom) 1.2.0 on 30 December 2026.

**[jellyfin.cbom.json](jellyfin.cbom.json)** is the list as a CycloneDX 1.7 file. The tables below leave out tests. The file has these places, too.

Make it yourself:

```
git clone --depth 1 --branch v12.4 https://github.com/jellyfin/jellyfin
npx qnsqy-cbom scan jellyfin --target-name Jellyfin --target-version 12.4 --output jellyfin.cbom.json
```

## Algorithms

| Algorithm | Where |
|---|---|
| MD5 | [Emby.Server.Implementations/Updates/InstallationManager.cs:586](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Emby.Server.Implementations/Updates/InstallationManager.cs#L586)<br>[Jellyfin.Server/Migrations/Routines/20250420210000_MoveExtractedFiles.cs:308](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Jellyfin.Server/Migrations/Routines/20250420210000_MoveExtractedFiles.cs#L308)<br>[MediaBrowser.Common/Extensions/BaseExtensions.cs:33](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/MediaBrowser.Common/Extensions/BaseExtensions.cs#L33) |
| PBKDF2-SHA-1 | [Emby.Server.Implementations/Cryptography/CryptographyProvider.cs:44](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Emby.Server.Implementations/Cryptography/CryptographyProvider.cs#L44) |
| PBKDF2-SHA-512 | [Emby.Server.Implementations/Cryptography/CryptographyProvider.cs:24](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Emby.Server.Implementations/Cryptography/CryptographyProvider.cs#L24)<br>[Emby.Server.Implementations/Cryptography/CryptographyProvider.cs:56](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Emby.Server.Implementations/Cryptography/CryptographyProvider.cs#L56) |
| SHA-1 | [Jellyfin.Api/Controllers/LiveTvController.cs:1005](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/Jellyfin.Api/Controllers/LiveTvController.cs#L1005)<br>[src/Jellyfin.LiveTv/Listings/SchedulesDirect.cs:777](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/src/Jellyfin.LiveTv/Listings/SchedulesDirect.cs#L777) |
| SHA-256 | [src/Jellyfin.LiveTv/Listings/XmlTvProgramEtag.cs:100](https://github.com/jellyfin/jellyfin/blob/83d0d0e7f76e23e2e085c8ff67d28b772d35967d/src/Jellyfin.LiveTv/Listings/XmlTvProgramEtag.cs#L100) |

See [about these files](../../../README.md#about-these-files).
