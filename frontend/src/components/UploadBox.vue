<template>
  <label class="upload-box">
    <input
      class="upload-input"
      type="file"
      accept="image/*"
      @change="handleUpload"
    />

    <div class="upload-title">
      Upload Product Image
    </div>

    <div class="upload-description">
      Find visually similar products
    </div>
  </label>
</template>

<script setup>
import { searchImage } from '../services/api'

const emit = defineEmits([
  'loading',
  'results'
])

const handleUpload = async (event) => {
  const file = event.target.files[0]

  if (!file) {
    return
  }

  emit('loading', true)

  try {
    const data = await searchImage(file)

    emit('results', data.results)
  } catch (e) {
    console.error(e)
  } finally {
    emit('loading', false)
  }
}
</script>