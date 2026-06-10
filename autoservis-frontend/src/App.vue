<template>
  <v-app>
    <v-app-bar color="primary" >
      <v-app-bar-title>
        Autoservis
      </v-app-bar-title>
    </v-app-bar>

    <v-main class="bg-grey-lighten-3">
    <v-container class="mt-6">

  <v-card class="mb-5">
    <v-tabs v-model="tab">

      <v-tab value="dashboard">
        Početna
      </v-tab>
            <v-tab value="vlasnici">
              Vlasnici
            </v-tab>

            <v-tab value="vozila">
              Vozila
            </v-tab>

            <v-tab value="mehanicari">
              Mehaničari
            </v-tab>

            <v-tab value="servisi">
              Servisi
            </v-tab>
          </v-tabs>
        </v-card>
        <Dashboard v-if="tab === 'dashboard'" />

        <Vlasnici v-if="tab === 'vlasnici'" />

        <Vozila v-if="tab === 'vozila'" />

        <Mehanicari v-if="tab === 'mehanicari'" />

        <Servisi v-if="tab === 'servisi'" />

      </v-container>
    </v-main>
  </v-app>
</template>

<script setup>
import { ref } from 'vue'
import Vlasnici from './components/Vlasnici.vue'
import Vozila from './components/Vozila.vue'
import Mehanicari from './components/Mehanicari.vue'
import Servisi from './components/Servisi.vue'
import Dashboard from './components/Dashboard.vue'
const tab = ref('dashboard')
</script>