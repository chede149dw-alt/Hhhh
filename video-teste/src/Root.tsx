import { Composition } from "remotion";
import { NovaColecao } from "./NovaColecao";
import { CuriosidadeMinecraft } from "./minecraft/CuriosidadeMinecraft";
import T from "./minecraft/timing.json";
import { CenaAbertura, DURACAO } from "./bussola/CenaAbertura";
import { TesteCabelo, DURACAO_LAB } from "./bussola/TesteCabelo";
import { Filme, DURACAO_FILME } from "./bussola/filme/Filme";
import { LabSombras, DURACAO_LAB2 } from "./sombras/Lab";
import { LabVila, DURACAO_LABVILA } from "./sombras/LabVila";
import { Filme2, DURACAO_FILME2 } from "./sombras/Filme2";
import { CapaSombras } from "./sombras/Capa";
import { LabHeroi, DURACAO_LAB3 } from "./heroi/Lab3";
import { LabCidade, DURACAO_LABCIDADE } from "./heroi/LabCidade";
import { Filme3, DURACAO_FILME3 } from "./heroi/Filme3";
import { Filme4, DURACAO_FILME4 } from "./ovo/Filme4";
import { LabFeras, DURACAO_LABFERAS } from "./ovo/LabFeras";
import { Filme5, Revisa5, DURACAO_FILME5 } from "./chamada/Filme5";
import { Lab5, DUR_LAB5 } from "./chamada/Lab5";
import { LabDragao, DUR_DRAGAO } from "./ovo/LabDragao";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition
      id="NovaColecao"
      component={NovaColecao}
      durationInFrames={300}
      fps={30}
      width={1080}
      height={1920}
    />
    <Composition
      id="CuriosidadeMinecraft"
      component={CuriosidadeMinecraft}
      durationInFrames={T.duration}
      fps={T.fps}
      width={1080}
      height={1920}
    />
    <Composition id="BussolaAbertura" component={CenaAbertura} durationInFrames={DURACAO} fps={30} width={1080} height={1920} />
    <Composition id="BussolaFilme" component={Filme} durationInFrames={DURACAO_FILME} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false }} />
    <Composition id="SombrasFilme" component={Filme2} durationInFrames={DURACAO_FILME2} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false }} />
    <Composition id="CapaSombras" component={CapaSombras} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition id="LabVila" component={LabVila} durationInFrames={DURACAO_LABVILA} fps={30} width={1080} height={1920} />
    <Composition id="ChamadaFilme" component={Filme5} durationInFrames={DURACAO_FILME5} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false }} />
    <Composition id="ChamadaSemLegenda" component={Filme5} durationInFrames={DURACAO_FILME5} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false, legenda: false }} />
    <Composition id="ChamadaRevisa" component={Revisa5} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ quadros: [0] }} calculateMetadata={({ props }) => ({ durationInFrames: Math.max(1, props.quadros.length) })} />
    <Composition id="Lab5" component={Lab5} durationInFrames={DUR_LAB5} fps={30} width={1080} height={1920} />
    <Composition id="LabDragao" component={LabDragao} durationInFrames={3} fps={30} width={1080} height={1920} defaultProps={{ vista: -2 }} />
    <Composition id="DragaoClipe" component={LabDragao} durationInFrames={DUR_DRAGAO} fps={30} width={1080} height={1920} />
    <Composition id="LabFeras" component={LabFeras} durationInFrames={DURACAO_LABFERAS} fps={30} width={1080} height={1920} />
    <Composition id="OvoSemLegenda" component={Filme4} durationInFrames={DURACAO_FILME4} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false, legenda: false }} />
    <Composition id="OvoFilme" component={Filme4} durationInFrames={DURACAO_FILME4} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false }} />
    <Composition id="HeroiFilme" component={Filme3} durationInFrames={DURACAO_FILME3} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false }} />
    <Composition id="CapaHeroi" component={Filme3} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ comAudio: false, capa: true }} />
    <Composition id="LabCidade" component={LabCidade} durationInFrames={DURACAO_LABCIDADE} fps={30} width={1080} height={1920} />
    <Composition id="LabHeroi" component={LabHeroi} durationInFrames={DURACAO_LAB3} fps={30} width={1080} height={1920} />
    <Composition id="LabSombras" component={LabSombras} durationInFrames={DURACAO_LAB2} fps={30} width={1080} height={1920} />
    <Composition id="LabCabelo" component={TesteCabelo} durationInFrames={DURACAO_LAB} fps={30} width={1080} height={1080} />
  </>
);
