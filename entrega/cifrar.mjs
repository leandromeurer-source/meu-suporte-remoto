// Cifra o programa pronto antes de ele subir como artefato do Actions. O repositório é público, qualquer conta do
// GitHub baixa o artefato, e o .exe leva dentro o endereço e a chave do servidor do TI.
//
//   node entrega/cifrar.mjs entrega/chave-publica.pem saida/Programa.exe
//
// Grava saida/Programa.exe.cifrado e apaga o original. Aqui só existe a chave PÚBLICA; a privada fica no computador do
// TI, fora do git. Quem decifra é o scripts/baixar-suporte-remoto.mjs do Meu Assistente: mudou o formato aqui, mude lá.
//
// Formato: "MSR1" | tamanho da chave embrulhada (2 bytes) | chave AES embrulhada (RSA-OAEP) | iv (12) | dados | selo (16)

import { constants, createCipheriv, publicEncrypt, randomBytes } from 'node:crypto'
import { readFileSync, rmSync, writeFileSync } from 'node:fs'

const [caminhoDaChave, arquivo] = process.argv.slice(2)
if (!caminhoDaChave || !arquivo) {
  console.error('uso: cifrar.mjs <chave-publica.pem> <arquivo>')
  process.exit(1)
}

const chave = randomBytes(32)
const iv = randomBytes(12)
const embrulhada = publicEncrypt(
  { key: readFileSync(caminhoDaChave), padding: constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' },
  chave,
)
const tamanho = Buffer.alloc(2)
tamanho.writeUInt16BE(embrulhada.length)

const cifra = createCipheriv('aes-256-gcm', chave, iv, { authTagLength: 16 })
const dados = Buffer.concat([cifra.update(readFileSync(arquivo)), cifra.final()])

writeFileSync(`${arquivo}.cifrado`, Buffer.concat([Buffer.from('MSR1'), tamanho, embrulhada, iv, dados, cifra.getAuthTag()]))
rmSync(arquivo)
console.log(`cifrado: ${arquivo}.cifrado`)
