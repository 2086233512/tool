<template>
  <section class="app-main">
    <router-view v-slot="{ Component, route }">
      <transition name="fade-transform" mode="out-in">
        <keep-alive :include="tagsViewStore.cachedViews">
          <component v-if="!route.meta.link" :is="Component" :key="route.path"/>
        </keep-alive>
      </transition>
    </router-view>
    <iframe-toggle />
    <copyright />
  </section>
</template>

<script setup>
import copyright from "./Copyright/index"
import iframeToggle from "./IframeToggle/index"
import useTagsViewStore from '@/store/modules/tagsView'

const route = useRoute()
const tagsViewStore = useTagsViewStore()

onMounted(() => {
  addIframe()
})

watchEffect(() => {
  addIframe()
})

function addIframe() {
  if (route.meta.link) {
    useTagsViewStore().addIframeView(route)
  }
}
</script>

<style lang="scss" scoped>
.app-main {
  /* 64= navbar  64  */
  min-height: calc(100vh - 64px);
  width: 100%;
  position: relative;
  overflow: hidden;
  padding: 24px;
  background-color: var(--neutral-50);
  transition: all var(--transition-normal);
}

.app-main:has(.copyright) {
  padding-bottom: 36px;
}

.fixed-header + .app-main {
  padding-top: 64px;
}

.hasTagsView {
  .app-main {
    /* 108 = navbar + tags-view = 64 + 44 */
    min-height: calc(100vh - 108px);
  }

  .fixed-header + .app-main {
    padding-top: 108px;
  }
}

// 适配暗黑模式
html.dark .app-main {
  background-color: var(--neutral-900);
}
</style>

<style lang="scss">
// fix css style bug in open el-dialog
.el-popup-parent--hidden {
  .fixed-header {
    padding-right: 6px;
  }
}

::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background-color: var(--neutral-100);
  border-radius: var(--border-radius-sm);
}

::-webkit-scrollbar-thumb {
  background-color: var(--neutral-400);
  border-radius: var(--border-radius-sm);
  transition: background-color var(--transition-fast);
}

::-webkit-scrollbar-thumb:hover {
  background-color: var(--neutral-500);
}

// 适配暗黑模式
html.dark ::-webkit-scrollbar-track {
  background-color: var(--neutral-800);
}

html.dark ::-webkit-scrollbar-thumb {
  background-color: var(--neutral-600);
}

html.dark ::-webkit-scrollbar-thumb:hover {
  background-color: var(--neutral-500);
}
</style>

