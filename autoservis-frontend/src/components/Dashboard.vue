<template>
  <v-card class="pa-4">
    <v-card-title>
      Sustav za evidenciju autoservisa
    </v-card-title>

    <v-card-text>
      <v-row>
        <v-col cols="12" md="3">
          <v-card color="blue" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
      <v-icon class="mr-2">mdi-account-group</v-icon>
          <h3>Vlasnici</h3>
          </div>
            <h1>{{ dashboard.broj_vlasnika }}</h1>
          </v-card>
        </v-col>

        <v-col cols="12" md="3">
          <v-card color="green" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
  <v-icon class="mr-2">mdi-car</v-icon>
  <h3>Vozila</h3>
</div>
            <h1>{{ dashboard.broj_vozila }}</h1>
          </v-card>
        </v-col>

        <v-col cols="12" md="3">
          <v-card color="orange" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
  <v-icon class="mr-2">mdi-account-wrench</v-icon>
  <h3>Mehaničari</h3>
</div>
            <h1>{{ dashboard.broj_mehanicara }}</h1>
          </v-card>
        </v-col>

        <v-col cols="12" md="3">
          <v-card color="purple" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
  <v-icon class="mr-2">mdi-wrench</v-icon>
  <h3>Servisi</h3>
</div>
            <h1>{{ dashboard.broj_servisa }}</h1>
          </v-card>
        </v-col>

        <v-col cols="12" md="6">
          <v-card color="teal" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
  <v-icon class="mr-2">mdi-cash-multiple</v-icon>
  <h3>Ukupna vrijednost servisa</h3>
</div>
            <h1>{{ dashboard.ukupna_cijena_servisa }} KM</h1>
          </v-card>
        </v-col>

        <v-col cols="12" md="6">
          <v-card color="indigo" class="pa-4 text-white">
            <div class="d-flex align-center mb-2">
  <v-icon class="mr-2">mdi-chart-line</v-icon>
  <h3>Prosječna cijena servisa</h3>
</div>
            <h1>{{ dashboard.prosjecna_cijena_servisa }} KM</h1>
          </v-card>
        </v-col>

      </v-row>
    </v-card-text>
  </v-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const API_URL = 'http://127.0.0.1:5000'

const dashboard = ref({
  broj_vlasnika: 0,
  broj_vozila: 0,
  broj_mehanicara: 0,
  broj_servisa: 0,
  ukupna_cijena_servisa: 0,
  prosjecna_cijena_servisa: 0
})

async function dohvatiDashboard() {
  const odgovor = await fetch(API_URL + '/dashboard')
  const podaci = await odgovor.json()

  dashboard.value = podaci
}

onMounted(async () => {
  await dohvatiDashboard()
})
</script>