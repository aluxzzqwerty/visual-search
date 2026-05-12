<template>
  <div class="results-grid">
    <ProductCard
      v-for="product in results"
      :key="product.image_path"
      :product="product"
    />
  </div>
</template>

<script setup>
import ProductCard from './ProductCard.vue'

defineProps({
  results: Array
})
</script>