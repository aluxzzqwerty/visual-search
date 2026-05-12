<template>
  <div class="card">
    <img
      :src="product.image_path"
      class="card-image"
    />

    <div class="card-content">
      <div class="card-score">
        {{ similarity }}% similarity
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  product: Object
})

const similarity = computed(() => {
  return (
    props.product.score * 100
  ).toFixed(2)
})
</script>