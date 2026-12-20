🔐 Simulação de Ataques de Força Bruta com Medusa, Hydra e Kali Linux (Mac M4)

📌 Sobre o projeto

Projeto prático desenvolvido durante o módulo Simulando um Ataque de Brute Force de Senhas com Medusa e Kali Linux, do Bootcamp Santander Cibersegurança, oferecido pela plataforma DIO.

O objetivo foi construir um laboratório controlado de cibersegurança para simular ataques de força bruta (Brute Force) e Password Spraying em serviços de rede e aplicações web, utilizando ferramentas de auditoria e análise de segurança.

Durante o desenvolvimento, foram realizados testes em serviços FTP, SMB e aplicação web DVWA, com validação dos acessos obtidos e estudo de medidas de mitigação.

🎯 Objetivos

- Configurar um laboratório de cibersegurança compatível com Mac M4 (Apple Silicon).
- Utilizar Kali Linux como máquina de auditoria.
- Implementar um ambiente vulnerável para testes controlados.
- Praticar técnicas de Brute Force e Password Spraying.
- Utilizar Medusa e THC-Hydra para auditoria de autenticação.
- Analisar respostas dos serviços e validar resultados.
- Identificar vulnerabilidades relacionadas à autenticação.
- Estudar medidas de prevenção e mitigação.

🖥️ 1. Arquitetura e configuração do laboratório

Adaptação para Mac M4 (Apple Silicon)

O laboratório original propunha a utilização de duas máquinas virtuais no VirtualBox: Kali Linux e Metasploitable 2.

Entretanto, devido à arquitetura ARM64 do processador Apple M4, a imagem tradicional do Metasploitable 2, compilada para x86/AMD64, não executava nativamente no ambiente.

Para contornar essa limitação, foi adotada uma arquitetura alternativa:

Máquina atacante:

- Kali Linux ARM64.
- Executado em máquina virtual pelo VirtualBox.
- Interface de rede configurada em NAT.
- Endereço de referência do host: "10.0.2.2".

Ambiente de destino:

- Docker Desktop para macOS.
- Container "tleemcjr/metasploitable2:latest".
- Emulação de arquitetura AMD64 por meio do Rosetta 2, conforme configuração do ambiente.

Mapeamento de portas

Para disponibilizar os serviços do container em portas alternativas no host, foi utilizado:

docker run --platform linux/amd64 --name metasploitable2 -p 2121:21 -p 2222:22 -p 8080:80 -p 4455:445 -it tleemcjr/metasploitable2:latest sh -c "/bin/services.sh && bash"

Validação da conectividade

A comunicação entre o Kali Linux e o ambiente de destino foi verificada utilizando o Nmap:

nmap -sV -p 2121,2222,8080,4455 10.0.2.2

O procedimento permitiu identificar os serviços disponibilizados nas portas mapeadas.

🧪 2. Cenários de testes realizados

Cenário 1 — Auditoria de autenticação FTP com Medusa

Serviço: FTP
Porta: 2121
Ferramenta: Medusa

Foi realizada uma simulação controlada de tentativas de autenticação utilizando listas de usuários e senhas previamente preparadas para o laboratório.

Comando utilizado:

medusa -h 10.0.2.2 -n 2121 -U usuarios.txt -P senhas.txt -M ftp -t 4

Desafio técnico superado:

Durante a execução, foi necessário ajustar as wordlists ("usuarios.txt" e "senhas.txt") e compreender a utilização correta dos parâmetros da ferramenta, incluindo as opções em letras maiúsculas.

Validação:

O acesso foi posteriormente validado por meio de uma conexão FTP manual, que retornou a mensagem:

"230 Login successful"

Evidências:

- "imagens/02-medusa-ftp.png"
- "imagens/03-validacao-ftp.png"

Cenário 2 — Testes de autenticação Web com THC-Hydra e DVWA

Aplicação: Damn Vulnerable Web Application (DVWA)
Porta: 8080
Ferramenta: THC-Hydra

Neste cenário, foram estudados mecanismos de autenticação em aplicações web.

Desafio técnico superado:

A primeira abordagem utilizando o módulo web-form do Medusa apresentou dificuldades devido à resposta HTTP 302 (redirecionamento).

Além disso, a página interna de treinamento da DVWA exigia uma sessão autenticada, identificada pelos parâmetros "PHPSESSID" e "security=low".

Solução aplicada:

Foi utilizada a ferramenta THC-Hydra, com o módulo "http-get-form", considerando os parâmetros de sessão e uma string específica para validar o resultado.

Comando utilizado no ambiente de laboratório:

hydra -L usuarios.txt -P senhas.txt -s 8080 10.0.2.2 http-get-form "/dvwa/vulnerabilities/brute/index.php:username=^USER^&password=^PASS^&Login=Login:H=Cookie\: security=low; PHPSESSID=<SEU_PHPSESSID>:S=Welcome" -t 4

Aprendizado técnico:

O cenário demonstrou a importância de compreender o funcionamento de sessões HTTP, cookies, redirecionamentos e respostas de autenticação para interpretar corretamente os resultados de uma auditoria.

Evidência:

- "imagens/04-hydra-dvwa.png"

Cenário 3 — Password Spraying em SMB com Medusa

Serviço: SMB
Porta: 4455
Ferramenta: Medusa

Neste cenário, foi estudada a técnica de Password Spraying.

Diferentemente do Brute Force tradicional, que testa várias senhas para uma conta, o Password Spraying utiliza uma senha por vez contra diferentes usuários.

Comando utilizado no ambiente controlado:

medusa -h 10.0.2.2 -n 4455 -U usuarios.txt -p <SENHA_TESTADA> -M smbnt -t 4

Aprendizado técnico:

Foi possível compreender as diferenças entre as abordagens de autenticação, especialmente a utilização do parâmetro "-p" para informar uma senha individual.

Evidência:

- "imagens/05-medusa-smb.png"

🛡️ 3. Medidas de mitigação e defesa

A partir dos cenários estudados, foram identificadas medidas importantes para reduzir os riscos relacionados a tentativas automatizadas de autenticação.

1. Política de senhas fortes

- Exigir senhas longas e difíceis de adivinhar.
- Impedir a utilização de senhas comuns ou comprometidas.
- Evitar credenciais padrão.

2. Account Lockout e Rate Limiting

- Limitar tentativas consecutivas de autenticação.
- Aplicar bloqueios temporários quando necessário.
- Monitorar padrões anormais de acesso.

3. Autenticação Multifator (MFA)

- Adicionar uma segunda etapa de verificação.
- Reduzir o impacto do comprometimento de credenciais.

4. Proteção de aplicações Web

- Implementar proteção contra CSRF.
- Utilizar CAPTCHA ou mecanismos equivalentes quando apropriado.
- Monitorar tentativas de autenticação.
- Configurar corretamente cookies e sessões.

5. Redução da superfície de ataque

- Desativar serviços legados e desnecessários.
- Evitar protocolos inseguros, como FTP sem criptografia.
- Manter sistemas atualizados.
- Restringir portas e serviços por meio de firewall.




## 📸 4. Evidências do projeto

### 01 — Reconhecimento de serviços com Nmap

![Reconhecimento com Nmap](imagens/01-nmap.png)

[🔎 Abrir imagem em tamanho original](imagens/01-nmap.png)

### 02 — Auditoria FTP com Medusa

![Teste FTP com Medusa](imagens/02-medusa-ftp.png)

[🔎 Abrir imagem em tamanho original](imagens/02-medusa-ftp.png)

### 03 — Validação de acesso FTP

![Validação de acesso FTP](imagens/03-validacao-ftp.png)

[🔎 Abrir imagem em tamanho original](imagens/03-validacao-ftp.png)

### 04 — Testes Web com Hydra e DVWA

![Testes de autenticação DVWA](imagens/04-hydra-dvwa.png)

[🔎 Abrir imagem em tamanho original](imagens/04-hydra-dvwa.png)

### 05 — Password Spraying em SMB

![Testes SMB com Medusa](imagens/05-medusa-smb.png)

[🔎 Abrir imagem em tamanho original](imagens/05-medusa-smb.png)

📚 5. Principais aprendizados

Durante o desenvolvimento deste projeto, foram trabalhados conhecimentos importantes de cibersegurança:

- Configuração de ambientes de laboratório em arquitetura ARM64.
- Utilização do Docker para execução de ambientes de teste.
- Reconhecimento de serviços e portas com Nmap.
- Utilização das ferramentas Medusa e THC-Hydra.
- Diferenças entre Brute Force e Password Spraying.
- Funcionamento de autenticação FTP, SMB e HTTP.
- Análise de cookies, sessões e respostas HTTP.
- Identificação de riscos e aplicação de medidas defensivas.

⚙️ 6. Tecnologias e ferramentas utilizadas

Tecnologia| Aplicação
Mac M4| Máquina hospedeira
VirtualBox 7.2| Virtualização
Kali Linux ARM64| Ambiente de auditoria
Docker Desktop| Execução do ambiente vulnerável
Rosetta 2| Emulação AMD64 no Apple Silicon
Metasploitable 2| Ambiente vulnerável de treinamento
DVWA| Aplicação web vulnerável
Nmap| Reconhecimento de serviços
Medusa| Auditoria de autenticação
THC-Hydra| Auditoria de autenticação Web

⚠️ 7. Considerações de segurança

Este projeto possui finalidade exclusivamente educacional.

Todos os testes devem ser executados somente em laboratórios próprios, ambientes controlados ou sistemas para os quais exista autorização expressa.

As técnicas apresentadas não devem ser utilizadas contra sistemas de terceiros sem autorização.

---

🎓 8. Origem do projeto

Plataforma: DIO — Digital Innovation One
Bootcamp: Santander Cibersegurança
Módulo: Simulando um Ataque de Brute Force de Senhas com Medusa e Kali Linux.

---

Desenvolvido para fins educacionais e como parte da construção do meu portfólio em Cibersegurança.