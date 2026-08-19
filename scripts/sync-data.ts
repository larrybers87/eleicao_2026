/**
 * dados/*.json (teses.json, candidatos_perfis.json) são a fonte canônica
 * (gerada/curada pelo pipeline Python em dados/build_data.py +
 * dados/build_perfis.py + edição manual, ver dados/LEIA-ME_handoff.md). O
 * app Vite precisa da própria cópia dentro de src/data/ pra poder importar
 * como módulo — esse script mantém as duas em sincronia, pra nunca mais
 * editar uma cópia sem atualizar a outra.
 *
 * Uso: npm run sync-data           (copia dados/ -> src/data/)
 *      npm run sync-data -- --check (só verifica se estão iguais, exit 1 se não)
 */
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const DADOS_DIR = path.resolve(__dirname, '..', 'dados')
const SRC_DATA_DIR = path.resolve(__dirname, '..', 'src', 'data')

const FILES = ['teses.json', 'candidatos_perfis.json']

const checkOnly = process.argv.includes('--check')

let outOfSync = false

for (const filename of FILES) {
  const source = path.join(DADOS_DIR, filename)
  const target = path.join(SRC_DATA_DIR, filename)

  const sourceContent = fs.readFileSync(source, 'utf-8')
  const targetContent = fs.existsSync(target) ? fs.readFileSync(target, 'utf-8') : null

  if (sourceContent === targetContent) {
    console.log(`✓ dados/${filename} e src/data/${filename} já estão sincronizados.`)
    continue
  }

  if (checkOnly) {
    console.error(`✗ src/data/${filename} está desatualizado em relação a dados/${filename}.`)
    outOfSync = true
    continue
  }

  fs.writeFileSync(target, sourceContent, 'utf-8')
  console.log(`✓ src/data/${filename} atualizado a partir de dados/${filename}.`)
}

if (checkOnly && outOfSync) {
  console.error('  Rode `npm run sync-data` para atualizar.')
  process.exit(1)
}
