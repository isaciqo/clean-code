

## O que é Código Limpo?

Código limpo não é apenas código que funciona. A principal ideia apresentada no início do livro é que código é lido muito mais vezes do que é escrito. Portanto, sua qualidade está diretamente ligada à sua legibilidade e à facilidade de manutenção. Código limpo é simples, direto, expressivo e intencional. Ele não surpreende negativamente quem o lê. Cada linha deve ter um propósito claro. Não existe excesso de responsabilidade escondida. A estrutura do sistema deve refletir a lógica do domínio, e não improvisos técnicos acumulados ao longo do tempo. Além disso, código limpo tende a ser pequeno, coeso e organizado, reduzindo complexidade acidental.

Como desenvolvedor backend, isso me faz refletir bastante sobre APIs que crescem rápido demais. Muitas vezes priorizamos entrega e deixamos "para depois" a organização. O problema é que esse "depois" vira dívida técnica acumulada. Clean Code me reforça que qualidade não é luxo — é estratégia de sobrevivência do sistema. Em ambientes bancários ou sistemas de alta criticidade, código confuso não é apenas feio: é risco operacional.

Exemplo conceitual: imagine um método chamado process(). Sem contexto, ele não comunica nada. Agora compare com processPaymentAuthorization(). O segundo já transmite intenção. Código limpo é isso: reduzir a carga cognitiva de quem está lendo. Se alguém precisa abrir três arquivos para entender uma única linha, algo provavelmente está errado.