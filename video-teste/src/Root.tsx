import { Composition } from "remotion";
import { NovaColecao } from "./NovaColecao";
import { CuriosidadeMinecraft } from "./minecraft/CuriosidadeMinecraft";
import T from "./minecraft/timing.json";
import { CenaAbertura, DURACAO } from "./bussola/CenaAbertura";
import { TesteCabelo, DURACAO_LAB } from "./bussola/TesteCabelo";
import { Filme, DURACAO_FILME } from "./bussola/filme/Filme";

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
    <Composition id="LabCabelo" component={TesteCabelo} durationInFrames={DURACAO_LAB} fps={30} width={1080} height={1080} />
  </>
);
