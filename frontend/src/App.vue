<template>
  <div class="container">
    <h1 class="title">
      Visual Search
    </h1>

    <p class="subtitle">
      AI-powered product similarity search
    </p>

    <UploadBox
      @loading="setLoading"
      @results="setResults"
    />

    <Loader v-if="loading" />

    <SearchResults
      v-else-if="results.length"
      :results="results"
    />

    <EmptyState v-else />
  </div>
</template>

<script setup>
import { ref } from 'vue'

import UploadBox from './components/UploadBox.vue'
import SearchResults from './components/SearchResults.vue'
import Loader from './components/Loader.vue'
import EmptyState from './components/EmptyState.vue'

const loading = ref(false)

const results = ref([])

const setLoading = (value) => {
  loading.value = value
}

const setResults = (value) => {
  results.value = value
}
</script>