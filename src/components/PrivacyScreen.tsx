export default function PrivacyScreen() {
  return (
    <div className="max-w-2xl mx-auto flex flex-col gap-6 text-sm text-slate-700 leading-relaxed">
      <div>
        <h2 className="text-2xl font-extrabold text-primary-900 tracking-tight mb-2">Privacidade</h2>
        <p className="text-slate-500 text-sm">
          Como este site trata (ou não trata) os seus dados.
        </p>
      </div>

      <section className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-5">
        <h3 className="font-semibold text-primary-800 mb-2">1. Uso normal do site: nada sai do seu navegador</h3>
        <p>
          Responder ao questionário e ver o seu resultado não envia absolutamente nada a nenhum
          servidor. Não há analytics de terceiros, não há cookies de identificação e não há
          telemetria "silenciosa" — as suas respostas existem só na memória da aba aberta e somem
          quando você a fecha ou clica em "Refazer o questionário". Esse é o comportamento padrão e
          continua sendo o padrão mesmo com o item 2 abaixo.
        </p>
      </section>

      <section className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-5">
        <h3 className="font-semibold text-primary-800 mb-2">2. A única exceção: contribuição opcional na tela de resultado</h3>
        <p>
          Na tela de resultado existe um card separado, com um checkbox <strong>desmarcado por
          padrão</strong>, oferecendo enviar suas respostas de forma anônima para uso futuro em
          estatísticas agregadas. Nada é enviado ao marcar o checkbox — só ao clicar
          explicitamente em "Enviar". Se você não interagir com esse card, nenhum request é feito e
          você pode fechar a aba normalmente.
        </p>
      </section>

      <section className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-5">
        <h3 className="font-semibold text-primary-800 mb-2">3. O que é enviado, exatamente, se você optar por contribuir</h3>
        <ul className="list-disc pl-5 space-y-1">
          <li>Um identificador aleatório gerado no seu navegador (<code className="text-xs bg-slate-100 px-1 py-0.5 rounded">crypto.randomUUID()</code>), só para essa sessão — não persiste entre visitas e não identifica você nem seu dispositivo.</li>
          <li>Data/hora do envio.</li>
          <li>Suas respostas a cada pergunta (posição escolhida e se foi marcada como "importante para mim").</li>
          <li>O resultado calculado: percentual de compatibilidade com cada candidato.</li>
        </ul>
        <p className="mt-3 font-medium">Não é enviado, em nenhuma hipótese:</p>
        <ul className="list-disc pl-5 space-y-1">
          <li>Nome, e-mail ou qualquer identificador pessoal.</li>
          <li>Endereço IP — o servidor não grava o IP do request em nenhum lugar.</li>
          <li>Geolocalização, user-agent ou identificador de dispositivo.</li>
          <li>Qualquer campo de texto livre (o questionário não tem perguntas abertas).</li>
        </ul>
      </section>

      <section className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-5">
        <h3 className="font-semibold text-primary-800 mb-2">4. Para que serve</h3>
        <p>
          A finalidade é exclusivamente estatística agregada futura, sobre o perfil das pessoas que
          responderam ao questionário (por exemplo: quais eixos temáticos geram mais divergência,
          qual a distribuição de compatibilidade por candidato). Não há uso comercial nem
          político-partidário dos dados, e nenhum dado individual é publicado — só agregados.
        </p>
      </section>

      <p className="text-xs text-muted text-center pt-2">
        Ferramenta de caráter informativo e não-partidário. Dúvidas sobre este texto podem ser
        tratadas diretamente com quem mantém o projeto.
      </p>
    </div>
  )
}
