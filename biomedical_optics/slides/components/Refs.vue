<!-- Références en pied de slide : <Refs :items="['[1] …', '[2] …']" />
     ou avec un contenu libre dans le slot. -->
<script setup lang="ts">
defineProps<{ items?: string[] }>()
</script>

<template>
  <footer class="refs">
    <slot>
      <div v-for="(r, i) in items" :key="i" v-html="r" />
    </slot>
  </footer>
</template>

<style scoped>
.refs {
  position: absolute;
  left: 3.5rem;
  right: 3.5rem;
  bottom: 0.9rem;
  padding-top: 0.25rem;
  border-top: 1px solid #c9d2e0;
  font-size: 0.55rem;
  line-height: 1.25;
  color: #4b5563;
}
.refs :deep(a) { color: inherit; }
</style>
