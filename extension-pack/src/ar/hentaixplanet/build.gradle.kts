import io.github.keiyoushi.gradle.api.ContentWarning

plugins {
    alias(kei.plugins.extension)
}

yuzono {
    name = "HentaiXPlanet"
    versionCode = 6 // QARI_WEBVIEW_RUNTIME_FALLBACK_V1
    contentWarning = ContentWarning.NSFW
    libVersion = "14"

    source {
        lang = "ar"
        baseUrl = "https://hentaixplanet.com"
    }
}

dependencies {
    implementation(project(":lib:playlistutils"))
}
