<script setup>
// Horizontal bars with the value written at the end of each one. Each row is
// [label, value] or [label, value, note]; rows named in `strong` take the accent colour.
// The bars are scaled to `max`, or to the largest value when it is not given.
import { computed } from 'vue'

const props = defineProps({
  rows: { type: Array, required: true },
  max: { type: Number, default: 0 },
  strong: { type: Array, default: () => [] },
})

const scale = computed(() => props.max || Math.max(...props.rows.map((row) => row[1])))
</script>

<template>
  <div class="bars" role="list">
    <div v-for="row in rows" :key="row[0]" class="bar-row" role="listitem">
      <span class="bar-label">{{ row[0] }}</span>
      <span class="bar-track">
        <span class="bar" :class="{ strong: strong.includes(row[0]) }" :style="{ width: (100 * row[1]) / scale + '%' }" />
        <span class="bar-value">{{ row[1] }}</span>
      </span>
      <span class="bar-note">{{ row[2] }}</span>
    </div>
  </div>
</template>
