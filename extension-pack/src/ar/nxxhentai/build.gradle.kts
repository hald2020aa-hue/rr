import io.github.keiyoushi.gradle.api.ContentWarning

plugins {
    alias(kei.plugins.extension)
}

yuzono {
    name = "NXXHentai"
    versionCode = 7 // QARI_WEBVIEW_RUNTIME_FALLBACK_V1
    contentWarning = ContentWarning.NSFW
    libVersion = "14"

    source {
        lang = "ar"
        baseUrl = "https://nxxhentai.net"
    }
}

dependencies {
    implementation(project(":lib:playlistutils"))
}
